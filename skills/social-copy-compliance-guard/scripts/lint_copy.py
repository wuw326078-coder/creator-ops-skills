#!/usr/bin/env python3
"""Pre-publish copy compliance linter for marketplace listings and social posts."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
from zoneinfo import ZoneInfo

OFF_PLATFORM_PATTERNS = [
    r"加\s*[微vV]",
    r"\b(?:vx|wechat|wx)\s*[:：]",
    r"改价\s*0\.01",
    r"拍\s*0\.01",
    r"私下转账",
    r"站外交易",
]

RISKY_CLAIM_PATTERNS = [
    r"包过",
    r"100%\s*(?:通过|过审|guaranteed)",
    r"所有品牌",
    r"全网最低",
    r"绝对第一",
    r"秒解封",
]


def lint_copy(
    title: str,
    body: str,
    max_title_len: int = 30,
    tz_name: str = "Asia/Shanghai",
    quiet_start: int = 0,
    quiet_end: int = 8,
    check_quiet: bool = False,
) -> dict:
    errors = []
    warnings = []
    combined = f"{title}\n{body}"

    if title and len(title) > max_title_len:
        errors.append(f"title_too_long: {len(title)} > {max_title_len}")

    for pat in OFF_PLATFORM_PATTERNS:
        m = re.search(pat, combined, flags=re.IGNORECASE)
        if m:
            errors.append(f"off_platform_or_bait_detected: '{m.group(0)}'")

    for pat in RISKY_CLAIM_PATTERNS:
        m = re.search(pat, combined, flags=re.IGNORECASE)
        if m:
            errors.append(f"risky_absolute_claim: '{m.group(0)}'")

    if check_quiet:
        now = dt.datetime.now(ZoneInfo(tz_name))
        if quiet_start <= now.hour < quiet_end:
            warnings.append(f"inside_quiet_hours: {now.strftime('%H:%M')} ({tz_name})")

    return {
        "ok": len(errors) == 0,
        "title_length": len(title),
        "max_title_len": max_title_len,
        "errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit marketplace/social draft copy before publishing.")
    parser.add_argument("--title", default="", help="Draft title")
    parser.add_argument("--body", default="", help="Draft body text")
    parser.add_argument("--max-title-len", type=int, default=30)
    parser.add_argument("--tz", default="Asia/Shanghai")
    parser.add_argument("--quiet-start", type=int, default=0)
    parser.add_argument("--quiet-end", type=int, default=8)
    parser.add_argument("--check-quiet", action="store_true")
    args = parser.parse_args()

    res = lint_copy(
        title=args.title,
        body=args.body,
        max_title_len=args.max_title_len,
        tz_name=args.tz,
        quiet_start=args.quiet_start,
        quiet_end=args.quiet_end,
        check_quiet=args.check_quiet,
    )
    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0 if res["ok"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
