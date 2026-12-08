---
name: social-copy-compliance-guard
description: Pre-publish copy linter and cadence compliance checker for e-commerce listings and social posts. Enforces marketplace title length limits (e.g. 30-char cap), flags risky absolute/guarantee claims, flags off-platform diversion bait, and validates quiet-hours publishing windows. Use before publishing any marketplace listing or automated social post.
---

# Social Copy Compliance Guard Skill

Run `scripts/lint_copy.py` on every draft title and body **before publishing** to prevent platform takedowns, truncation bugs, and off-platform diversion penalties.

## Usage

```bash
python3 scripts/lint_copy.py \
  --title "Your Listing Title" \
  --body "Your listing description or post copy" \
  --max-title-len 30 \
  --quiet-start 0 \
  --quiet-end 8
```

## What It Checks

1. **Title Character Limit**: Fails hard if title exceeds `--max-title-len` (default `30` characters for strict CJK marketplaces).
2. **Absolute / Risky Claims**: Flags words like `"100% guaranteed"`, `"包过"`, `"全网最低"`, `"所有品牌"`.
3. **Off-Platform Diversion & Bait Pricing**: Flags patterns like `"拍0.01"`, `"加微"`, `"加V"`, `"vx:"`, `"telegram dm for bypass"`.
4. **Quiet-Hours Guard**: Warns or blocks writes during configured local quiet hours (e.g., `00:00–08:30`) to maintain natural human cadence.
