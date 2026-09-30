from __future__ import annotations

import json
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

USER_AGENT = "aurora-autonomy/0.1 (+https://github.com/hello-wangjj/aurora-autonomy; polite research tracker)"
TIMEOUT = 25

# 每个 host 的上次请求时间，保证串行采集时限速
_last_hit: dict[str, float] = {}
_min_interval: dict[str, float] = {}


class CollectorError(RuntimeError):
    pass


def configure_rate_limit(min_interval_by_host: dict[str, float], default_interval: float = 1.0) -> None:
    """min_interval_by_host: host → 最小间隔秒。未列出的 host 用 default_interval。"""
    global _default_interval
    _min_interval.clear()
    _min_interval.update(min_interval_by_host)
    _default_interval = default_interval


_default_interval = 1.0


def _throttle(url: str) -> None:
    host = urllib.parse.urlparse(url).netloc.lower()
    interval = _min_interval.get(host, _default_interval)
    now = time.monotonic()
    last = _last_hit.get(host, 0.0)
    wait = interval - (now - last)
    if wait > 0:
        time.sleep(wait)
    _last_hit[host] = time.monotonic()


def http_get(url: str, timeout: int = TIMEOUT) -> bytes:
    _throttle(url)
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "*/*",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def http_get_json(url: str, timeout: int = TIMEOUT) -> Any:
    raw = http_get(url, timeout=timeout)
    return json.loads(raw.decode("utf-8"))


def build_query(base: str, params: dict[str, Any]) -> str:
    pairs = []
    for k, v in params.items():
        if v is None:
            continue
        if isinstance(v, (list, tuple)):
            for item in v:
                pairs.append((k, str(item)))
        else:
            pairs.append((k, str(v)))
    return f"{base}?{urllib.parse.urlencode(pairs, doseq=True)}"


def safe_get(url: str, timeout: int = TIMEOUT) -> bytes:
    try:
        return http_get(url, timeout=timeout)
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        raise CollectorError(f"fetch failed: {url}: {exc}") from exc
