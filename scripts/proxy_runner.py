#!/usr/bin/env python3
"""Helper CLI for inspecting and answering ZOLTRAAK_PROXY_DIR requests."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def cmd_status(proxy_dir: Path) -> int:
    pending = proxy_dir / "pending_request.json"
    responses_dir = proxy_dir / "responses"
    cached = sorted(p.name for p in responses_dir.glob("*.txt")) if responses_dir.is_dir() else []
    print(f"proxy_dir={proxy_dir}")
    print(f"pending={pending.is_file()}")
    print(f"cached_responses={len(cached)}")
    if pending.is_file():
        data = json.loads(pending.read_text(encoding="utf-8"))
        print(f"prompt_hash={data.get('prompt_hash')} model={data.get('model')} response_path={data.get('response_path')}")
    return 0


def cmd_show(proxy_dir: Path) -> int:
    pending = proxy_dir / "pending_request.json"
    if not pending.is_file():
        print("NO_PENDING_REQUEST", file=sys.stderr)
        return 1
    data = json.loads(pending.read_text(encoding="utf-8"))
    print(data.get("prompt", ""))
    return 0


def cmd_respond(proxy_dir: Path, response_text: str) -> int:
    pending = proxy_dir / "pending_request.json"
    if not pending.is_file():
        print("NO_PENDING_REQUEST", file=sys.stderr)
        return 1
    data = json.loads(pending.read_text(encoding="utf-8"))
    response_path = Path(data["response_path"])
    response_path.parent.mkdir(parents=True, exist_ok=True)
    response_path.write_text(response_text, encoding="utf-8")
    pending.unlink(missing_ok=True)
    print(f"WROTE_RESPONSE: {response_path} ({len(response_text)} chars)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect and answer zoltraak_auto file-handoff proxy requests.")
    parser.add_argument("--proxy-dir", type=Path, default=Path(".zoltraak_proxy"), help="Proxy directory path")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("status", help="Show pending request and cache count")
    sub.add_parser("show", help="Print the pending prompt text")
    resp_p = sub.add_parser("respond", help="Write the LLM response for the pending request")
    resp_group = resp_p.add_mutually_exclusive_group(required=True)
    resp_group.add_argument("--text", help="Inline response text")
    resp_group.add_argument("--file", type=Path, help="Read response text from a UTF-8 file")
    args = parser.parse_args()

    if args.command == "status":
        return cmd_status(args.proxy_dir)
    if args.command == "show":
        return cmd_show(args.proxy_dir)
    text = args.file.read_text(encoding="utf-8") if args.file else args.text
    return cmd_respond(args.proxy_dir, text)


if __name__ == "__main__":
    raise SystemExit(main())
