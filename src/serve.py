"""本地预览 site/。"""

from __future__ import annotations

import argparse
import http.server
import logging
import socketserver
from functools import partial
from pathlib import Path

from .models import SITE_DIR

log = logging.getLogger("aurora.serve")


def main(argv: list[str] | None = None) -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    parser = argparse.ArgumentParser(prog="aurora-serve")
    parser.add_argument("--port", type=int, default=8787)
    parser.add_argument("--dir", type=Path, default=SITE_DIR)
    args = parser.parse_args(argv)

    directory: Path = args.dir
    directory.mkdir(parents=True, exist_ok=True)
    handler = partial(http.server.SimpleHTTPRequestHandler, directory=str(directory))
    with socketserver.TCPServer(("127.0.0.1", args.port), handler) as httpd:
        log.info("serving %s at http://127.0.0.1:%d/", directory, args.port)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            log.info("stopped")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
