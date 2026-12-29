"""最小 smoke test：用合成 records 断言生成产物（零依赖，stdlib unittest）。

覆盖：新闻同题去重、数据锚点与近 7 天窗口、首页脉冲、看板雷达快速筛选、
周报锚点周与人工区保护、精读队列状态流转、generate 幂等（同一份数据字节一致）。
"""

from __future__ import annotations

import re
import tempfile
import unittest
from datetime import date, datetime, time, timezone
from pathlib import Path
from unittest import mock

import io

from src import pipeline
from src.collectors.classics import records_from_entries
from src.generate.digest import data_anchor, recent_selection, render_digest
from src.generate.knowledge import render_paper_cards
from src.generate.queue import render_queue
from src.generate.radar_feed import render_radar_feed
from src.generate.search import build_search_index, tokenize
from src.generate.site import render_site
from src.models import Record, dedupe_news
from src.pdf_extract import extract_paper, extractive_summary, text_path_for
from src.score import apply_scores, score_record


def _make(
    rid: str,
    *,
    type: str = "paper",
    title: str,
    topics: list[str] | None = None,
    published: str = "2026-12-24T10:00:00Z",
    collected: str = "2026-12-25T09:00:00Z",
    frontier: float = 80.0,
    meta: dict | None = None,
    abstract: str = "",
) -> Record:
    return Record(
        id=rid,
        type=type,
        title=title,
        authors=["A. Author"],
        abstract=abstract or title,
        url=f"https://example.com/{rid}",
        source="arxiv" if type == "paper" else "hn",
        topics=topics if topics is not None else ["e2e-vla"],
        published_at=published,
        collected_at=collected,
        frontier_score=frontier,
        meta=meta or {},
    )


def _fixture() -> list[Record]:
    return [
        _make(
            "arxiv:2612.00001",
            title="4D radar fusion for autonomous driving",
            frontier=80.0,
            meta={"relevance": 80.0, "read_domain": "e2e-world-model", "read_hits": ["vla"]},
            abstract="A 4D radar and camera fusion detector for driving.",
        ),
        _make(
            "arxiv:2612.00002",
            title="Old paper outside the recent window",
            published="2026-12-10T10:00:00Z",
            frontier=90.0,
            meta={"relevance": 40.0},
        ),
        _make(
            "hn:1",
            type="news",
            title="Waymo expands robotaxi service!",
            topics=["industry"],
            published="2026-12-23T08:00:00Z",
            frontier=55.0,
            meta={"upvotes": 10},
        ),
        _make(
            "hn:2",
            type="news",
            title="Waymo expands robotaxi service",
            topics=["industry"],
            published="2026-12-23T08:00:00Z",
            frontier=55.0,
            meta={"upvotes": 3},
        ),
    ]


class DedupeTest(unittest.TestCase):
    def test_same_title_keeps_stronger(self) -> None:
        recs = _fixture()
        out = dedupe_news(recs)
        news = [r for r in out if r.type == "news"]
        self.assertEqual(len(news), 1)
        self.assertEqual(news[0].id, "hn:1")  # upvotes 10 > 3
        self.assertEqual(len([r for r in out if r.type == "paper"]), 2)

    def test_non_news_untouched(self) -> None:
        recs = [
            _make("arxiv:1", title="Same title"),
            _make("arxiv:2", title="Same title"),
        ]
        self.assertEqual(len(dedupe_news(recs)), 2)


class AnchorTest(unittest.TestCase):
    def test_anchor_is_latest_collected(self) -> None:
        recs = _fixture()
        self.assertEqual(data_anchor(recs), date(2026, 12, 25))
        self.assertIsNone(data_anchor([]))

    def test_recent_window_7_days(self) -> None:
        recs = dedupe_news(_fixture())
        sel = recent_selection(recs, date(2026, 12, 25), 7, 5)
        self.assertEqual([r.id for r in sel["papers"]], ["arxiv:2612.00001"])
        self.assertEqual([r.id for r in sel["others"]], ["hn:1"])


class GenerateSmokeTest(unittest.TestCase):
    def test_site_and_digest(self) -> None:
        recs = dedupe_news(_fixture())
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp) / "site"
            content = Path(tmp) / "content"

            render_site(recs, site)
            home = (site / "index.html").read_text(encoding="utf-8")
            self.assertIn("近 7 天新增论文", home)
            # 脉冲：近 7 天论文 1 ｜ 高分论文 2（两篇都 ≥60）｜ 近 7 天行业 1
            nums = re.findall(r'<div class="num">(\d+)</div>', home)
            self.assertEqual(nums[:3], ["1", "2", "1"])
            # 周报页只到数据锚点所在周，不产生空的新周
            self.assertTrue((site / "digests" / "2026-W52.html").exists())
            self.assertFalse((site / "digests" / "2026-W53.html").exists())

            papers = (site / "papers" / "index.html").read_text(encoding="utf-8")
            self.assertIn('data-tag="radar"', papers)
            self.assertEqual(papers.count('data-tags="radar"'), 1)

            digest = render_digest(recs, content)
            self.assertEqual(digest, content / "digests" / "2026-W52.md")
            text = digest.read_text(encoding="utf-8")
            self.assertIn("4D radar fusion for autonomous driving", text)
            self.assertFalse((content / "digests" / "2026-W53.md").exists())
            self.assertIsNone(render_digest([], content))

    def test_manual_area_preserved(self) -> None:
        recs = dedupe_news(_fixture())
        with tempfile.TemporaryDirectory() as tmp:
            content = Path(tmp)
            digest_path = content / "digests" / "2026-W52.md"
            digest_path.parent.mkdir(parents=True)
            digest_path.write_text(
                "# 周报 2026-W52\n\n## 编者按（人工维护，生成器不碰）\n\n手写编者按\n\n"
                "<!-- aurora:begin -->\nold\n<!-- aurora:end -->\n",
                encoding="utf-8",
            )
            render_digest(recs, content)
            text = digest_path.read_text(encoding="utf-8")
            self.assertIn("手写编者按", text)
            self.assertIn("4D radar fusion for autonomous driving", text)
            self.assertNotIn("\nold\n", text)

    def test_queue_status_flow(self) -> None:
        recs = dedupe_news(_fixture())
        with tempfile.TemporaryDirectory() as tmp:
            content = Path(tmp)
            (content / "papers" / "arXiv_2612.00001").mkdir(parents=True)
            queue_md = content / "papers" / "queue.md"
            queue_md.write_text(
                "# 精读队列\n\n手写顺序\n\n<!-- aurora:begin -->\nold\n<!-- aurora:end -->\n",
                encoding="utf-8",
            )
            out = render_queue(recs, content)
            text = out.read_text(encoding="utf-8")
            self.assertIn("手写顺序", text)
            self.assertIn("已完成精读（1 篇）", text)
            self.assertIn("arxiv:2612.00001", text)
            self.assertNotIn("arxiv:2612.00002", text)  # relevance 40 低于队列阈值

    def test_card_relevance_gate(self) -> None:
        recs = [
            _make("arxiv:clean", title="Good driving paper", frontier=80.0, meta={"relevance": 70.0}),
            _make("arxiv:lowrel", title="Low relevance paper", frontier=80.0, meta={"relevance": 50.0}),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            created, skipped = render_paper_cards(recs, Path(tmp))
            self.assertEqual([p.name for p in created], ["arXiv_clean.md"])
            self.assertEqual(skipped, 0)

    def test_queue_radar_exemption(self) -> None:
        # 主阈值 70：65 分普通论文不进；62 分雷达论文靠快速筛选豁免（≥60）进
        recs = [
            _make(
                "arxiv:radar-mid",
                title="4D radar detector for driving",
                frontier=30.0,
                meta={"relevance": 62.0, "read_domain": "radar-fusion", "read_hits": ["radar"]},
            ),
            _make(
                "arxiv:plain-mid",
                title="Plain driving policy",
                frontier=30.0,
                meta={"relevance": 65.0, "read_domain": "e2e-world-model", "read_hits": ["vla"]},
            ),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            text = render_queue(recs, Path(tmp)).read_text(encoding="utf-8")
            self.assertIn("arxiv:radar-mid", text)
            self.assertNotIn("arxiv:plain-mid", text)

    def test_site_idempotent(self) -> None:
        recs = dedupe_news(_fixture())
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp) / "site"
            render_site(recs, site)
            first = {
                str(p.relative_to(site)): p.read_bytes()
                for p in sorted(site.rglob("*"))
                if p.is_file()
            }
            render_site(recs, site)
            second = {
                str(p.relative_to(site)): p.read_bytes()
                for p in sorted(site.rglob("*"))
                if p.is_file()
            }
            self.assertEqual(first, second)


class PdfExtractTest(unittest.TestCase):
    def test_extractive_summary_deterministic_and_ordered(self) -> None:
        text = (
            "4D radar fusion improves autonomous driving perception at long range. "
            "Camera and radar fusion is robust under adverse weather conditions. "
            "A small note about weather. "
            "Radar fusion with camera extends the perception range for driving."
        )
        summary = extractive_summary(text, max_sentences=2)
        self.assertEqual(summary, extractive_summary(text, max_sentences=2))
        self.assertTrue(summary)
        self.assertIn("radar", summary.lower())
        self.assertLess(summary.index("4D radar"), summary.index("Radar fusion with camera"))

    def test_text_path_and_missing_pdf_error(self) -> None:
        self.assertEqual(text_path_for("arxiv:2609.39841").name, "arXiv_2609.39841.txt")
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch("src.pdf_extract.CONTENT_DIR", Path(tmp)):
                with self.assertRaises(Exception):
                    extract_paper("arxiv:9999.99999")

    def test_extractive_summary_empty(self) -> None:
        self.assertEqual(extractive_summary(""), "")


class ReadingTaskTest(unittest.TestCase):
    def test_reading_task_prints_brief_without_marking_done(self) -> None:
        rec = _make(
            "arxiv:2612.20001",
            title="4D radar fusion for autonomous driving",
            abstract="A 4D radar and camera fusion detector for driving.",
            meta={"relevance": 80.0, "read_domain": "radar-fusion", "read_hits": ["radar", "4d radar"]},
        )
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            buf = io.StringIO()
            with mock.patch.object(pipeline, "load_records", return_value=[rec]), mock.patch.object(
                pipeline, "CONTENT_DIR", tmp_path
            ), mock.patch.object(pipeline, "fetch") as fet:
                with mock.patch("sys.stdout", buf):
                    pipeline.reading_task("arxiv:2612.20001")
                fet.assert_called_once_with("arxiv:2612.20001")
            out = buf.getvalue()
            self.assertIn("# 精读任务 arxiv:2612.20001", out)
            self.assertIn("arXiv_2612.20001.pdf", out)
            self.assertIn("预期产物目录", out)
            self.assertFalse((tmp_path / "papers" / "arXiv_2612.20001").exists())

    def test_reading_task_errors_on_missing_or_non_arxiv(self) -> None:
        with mock.patch.object(pipeline, "load_records", return_value=[]):
            with self.assertRaises(Exception):
                pipeline.reading_task("arxiv:9999.99999")
            with self.assertRaises(Exception):
                pipeline.reading_task("pi:abc")


class SearchIndexTest(unittest.TestCase):
    def test_tokenize_filters_stopwords_and_short_tokens(self) -> None:
        self.assertEqual(tokenize("4D Radar and Camera-Fusion for driving"), ["4d", "radar", "camera", "fusion", "driving"])
        self.assertEqual(tokenize(""), [])

    def test_build_search_index_title_boost_and_postings(self) -> None:
        recs = [
            _make(
                "arxiv:search-a",
                title="4D Radar Fusion",
                abstract="Radar and camera fusion for driving.",
            ),
            _make(
                "arxiv:search-b",
                title="Occupancy World Model",
                abstract="A world model for driving.",
            ),
        ]
        idx = build_search_index(recs)
        self.assertEqual(idx["schema"], 1)
        self.assertEqual(idx["n"], 2)
        self.assertEqual(idx["ids"], ["arxiv:search-a", "arxiv:search-b"])
        # radar: 标题 ×3 + 摘要 1 = 4；world: 标题 ×3 + 摘要 1 = 4（doc idx 1）
        self.assertEqual(idx["postings"]["radar"], [0, 4])
        self.assertEqual(idx["postings"]["world"], [1, 4])
        self.assertNotIn("and", idx["postings"])
        self.assertNotIn("for", idx["postings"])

    def test_site_writes_search_index_and_search_ui(self) -> None:
        recs = dedupe_news(_fixture())
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp) / "site"
            render_site(recs, site)
            index_js = (site / "search-index.js").read_text(encoding="utf-8")
            self.assertTrue(index_js.startswith("window.AURORA_SEARCH = "))
            self.assertIn('"arxiv:2612.00001"', index_js)
            papers = (site / "papers" / "index.html").read_text(encoding="utf-8")
            self.assertIn('id="search"', papers)
            self.assertIn('../search-index.js', papers)
            self.assertIn('data-id="arxiv:2612.00001"', papers)


class RadarFeedTest(unittest.TestCase):
    def _feed_records(self) -> list[Record]:
        return [
            _make(
                "arxiv:2612.10001",
                title="4D radar fusion for autonomous driving",
                abstract="A 4D radar and camera fusion detector for driving.",
                published="2026-12-20T10:00:00Z",
                collected="2026-12-25T09:00:00Z",
                frontier=70.0,
                meta={"relevance": 88.0, "github_url": "https://github.com/x/y", "venue": "CVPR"},
            ),
            _make(
                "arxiv:2612.10002",
                title="Radar-camera fusion for 3D detection",
                abstract="Radar-camera fusion with 4D radar.",
                published="2026-12-22T10:00:00Z",
                collected="2026-12-25T09:00:00Z",
                frontier=50.0,
                meta={"relevance": 70.0},
            ),
            _make(
                "arxiv:2612.10003",
                title="Radar detection only",
                abstract="Radar detection for driving.",  # radar-fusion 命中仅 1（radar）不足 2
                published="2026-12-20T10:00:00Z",
                collected="2026-12-25T09:00:00Z",
                meta={"relevance": 90.0},
            ),
            _make(
                "pi:non-arxiv",
                title="4D radar fusion for autonomous driving",
                abstract="A 4D radar and camera fusion detector.",
                published="2026-12-20T10:00:00Z",
                collected="2026-12-25T09:00:00Z",
                meta={"relevance": 99.0},
            ),
            _make(
                "hn:radar-news",
                type="news",
                title="4D radar fusion for autonomous driving",
                abstract="A 4D radar and camera fusion detector.",
                published="2026-12-20T10:00:00Z",
                collected="2026-12-25T09:00:00Z",
                meta={"relevance": 99.0},
            ),
            _make(
                "arxiv:2612.10004",
                title="4D radar fusion for autonomous driving",
                abstract="A 4D radar and camera fusion detector.",
                published="2025-01-01T10:00:00Z",  # 超 120 天窗口
                collected="2026-12-25T09:00:00Z",
                meta={"relevance": 99.0},
            ),
            _make(
                "arxiv:2612.10005",
                title="4D radar fusion for autonomous driving",
                abstract="A 4D radar and camera fusion detector.",
                published="",  # 缺日期
                collected="2026-12-25T09:00:00Z",
                meta={"relevance": 99.0},
            ),
        ]

    def test_filters_and_schema(self) -> None:
        import json

        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp) / "site"
            path = render_radar_feed(self._feed_records(), site)
            self.assertIsNotNone(path)
            payload = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(payload["schema"], 1)
            self.assertEqual(payload["anchor"], "2026-12-25")
            self.assertEqual(payload["count"], 2)
            self.assertEqual([i["id"] for i in payload["items"]], ["arxiv:2612.10001", "arxiv:2612.10002"])
            first = payload["items"][0]
            self.assertIn("radar", first["quick_hits"])
            self.assertIn("4d radar", first["read_hits"])
            self.assertEqual(first["relevance"], 88.0)
            self.assertEqual(first["github_url"], "https://github.com/x/y")
            self.assertEqual(first["venue"], "CVPR")
            self.assertEqual(first["published_at"], "2026-12-20")

    def test_idempotent_and_max_items(self) -> None:
        recs = self._feed_records()
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp) / "site"
            p1 = render_radar_feed(recs, site)
            b1 = p1.read_bytes()
            p2 = render_radar_feed(recs, site)
            self.assertEqual(b1, p2.read_bytes())
            with mock.patch("src.generate.radar_feed.MAX_ITEMS", 1):
                p3 = render_radar_feed(recs, site)
            import json

            self.assertEqual(json.loads(p3.read_text(encoding="utf-8"))["count"], 1)

    def test_empty_records_returns_none(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp) / "site"
            self.assertIsNone(render_radar_feed([], site))
            self.assertFalse((site / "feeds" / "radar.json").exists())


class RescoreTest(unittest.TestCase):
    def test_apply_scores_with_fixed_now_is_deterministic(self) -> None:
        rec = _make(
            "arxiv:score-fixed",
            title="4D radar fusion for autonomous driving",
            published="2026-12-20T10:00:00Z",
            collected="2026-12-25T09:00:00Z",
        )
        now = datetime(2026, 12, 25, 23, 59, 59, tzinfo=timezone.utc)
        first = apply_scores([rec], now=now)[0]
        second = apply_scores([rec], now=now)[0]
        self.assertEqual(first.frontier_score, second.frontier_score)
        self.assertEqual(first.frontier_score, score_record(rec, now=now))

        older = _make(
            "arxiv:score-older",
            title="4D radar fusion for autonomous driving",
            published="2026-11-01T10:00:00Z",
            collected="2026-12-25T09:00:00Z",
        )
        self.assertLess(apply_scores([older], now=now)[0].frontier_score, first.frontier_score)

    def test_rescore_anchors_frontier_to_data_anchor(self) -> None:
        rec = _make(
            "arxiv:rescore-anchor",
            title="4D radar fusion for autonomous driving",
            abstract="A 4D radar and camera fusion detector for driving.",
            published="2026-12-20T10:00:00Z",
            collected="2026-12-25T09:00:00Z",
            meta={},
        )
        anchor_now = datetime.combine(date(2026, 12, 25), time.max, tzinfo=timezone.utc)
        expected = score_record(rec, now=anchor_now)
        with mock.patch.object(pipeline, "load_records", return_value=[rec]), mock.patch.object(
            pipeline, "save_records"
        ) as save:
            pipeline.rescore()
        saved = save.call_args.args[0]
        self.assertEqual(len(saved), 1)
        self.assertEqual(saved[0].frontier_score, expected)
        self.assertIn("radar", saved[0].meta["read_hits"] or [])
        self.assertEqual(saved[0].meta["read_domain"], "radar-fusion")


class ClassicsTest(unittest.TestCase):
    def test_records_from_entries_marks_classic(self) -> None:
        entries = [
            {
                "id": "http://arxiv.org/abs/2303.12077v3",
                "title": "VAD: Vectorized Scene Representation",
                "summary": "abstract",
                "published": "2023-03-21T00:00:00Z",
                "updated": "",
                "authors": ["A. Author"],
                "pdf_url": "https://arxiv.org/pdf/2303.12077",
            },
            {
                "id": "http://arxiv.org/abs/9999.99999v1",
                "title": "Not in wanted list",
                "summary": "",
                "published": "",
                "updated": "",
                "authors": [],
                "pdf_url": "",
            },
        ]
        recs = records_from_entries(entries, ["2303.12077"])
        self.assertEqual([r.id for r in recs], ["arxiv:2303.12077"])
        self.assertTrue(recs[0].meta["classic"])
        self.assertEqual(recs[0].source, "arxiv")
        self.assertEqual(recs[0].published_at, "2023-03-21T00:00:00Z")

    def test_classic_exemptions(self) -> None:
        classic = _make(
            "arxiv:2303.12077",
            title="VAD old classic",
            published="2023-03-21T10:00:00Z",
            frontier=12.0,
            meta={"relevance": 20.0, "classic": True},
        )
        with tempfile.TemporaryDirectory() as tmp:
            content = Path(tmp)
            text = render_queue([classic], content).read_text(encoding="utf-8")
            self.assertIn("arxiv:2303.12077", text)
            self.assertIn("（经典）", text)
            created, _ = render_paper_cards([classic], content)
            self.assertEqual([p.name for p in created], ["arXiv_2303.12077.md"])
            card = created[0].read_text(encoding="utf-8")
            self.assertIn("经典论文卡片", card)

        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp) / "site"
            render_site([classic], site)
            # 经典不进周报，也不产生历史单篇周页
            self.assertFalse((site / "digests" / "2023-W12.html").exists())
            papers = (site / "papers" / "index.html").read_text(encoding="utf-8")
            self.assertIn('data-tag="classic"', papers)
            self.assertEqual(papers.count('data-tags="classic"'), 1)


if __name__ == "__main__":
    unittest.main()
