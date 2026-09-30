from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

USER_AGENT = "aurora-autonomy/0.1 (+research tracker)"
TIMEOUT = 25


def http_get(url: str, timeout: int = TIMEOUT) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "*/*"})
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


class CollectorError(RuntimeError):
    pass


def safe_get(url: str, timeout: int = TIMEOUT) -> bytes:
    try:
        return http_get(url, timeout=timeout)
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        raise CollectorError(f"fetch failed: {url}: {exc}") from exc
