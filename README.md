# Creator Ops Skills — Open-Source AI Agent Skills Pack

Production-tested, zero-bloat **Agent Skills** (`SKILL.md` + runnable scripts) for **Antigravity, Claude Code, Codex, and OpenClaw** focused on **short-video localization, automated HD e-commerce poster design, and platform-safe social publishing**.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

---

## Included Skills

| Skill | What It Automates | Key Script / Engine |
|---|---|---|
| [`short-drama-localizer`](skills/short-drama-localizer/SKILL.md) | Local Whisper ASR + translation + soft Gaussian blur mask over hardcoded subtitles + 9:16 ASS caption burn-in & lossless episode stitching | Powered by [`dramasub`](https://github.com/YOUR_GITHUB_USERNAME/dramasub) |
| [`hd-promo-poster-kit`](skills/hd-promo-poster-kit/SKILL.md) | Renders crisp `1000×1000` product covers, `1080×1350` social feed posters, and `1200×900` banners from JSON via headless Chromium — zero Figma/Canva needed | [`scripts/render_poster.py`](skills/hd-promo-poster-kit/scripts/render_poster.py) |
| [`social-copy-compliance-guard`](skills/social-copy-compliance-guard/SKILL.md) | Pre-publish safety linter: enforces marketplace title length caps, flags risky guarantee/absolute claims & off-platform diversion bait, and validates quiet-hours schedules | [`scripts/lint_copy.py`](skills/social-copy-compliance-guard/scripts/lint_copy.py) |

---

## 1-Command Install

### Install into Antigravity (`~/.gemini/config/skills/`)
```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/creator-ops-skills.git
cd creator-ops-skills
./install.sh antigravity
```

### Install into Project-Local Agent Folder (`.agents/skills/`)
```bash
./install.sh local
```

### Install a Single Skill Only
```bash
cp -r skills/hd-promo-poster-kit ~/.gemini/config/skills/
```

---

## Roadmap & Pro Studio Bundle

We continuously package battle-tested creator & e-commerce automation skills from real production workflows into this repo.
- Need a **Visual Web Studio UI + AI Voiceover Dubbing + Commercial Templates** for short-drama localization? Check out **[DramaSub Studio Pro](https://YOUR_GITHUB_USERNAME.github.io/dramasub/)**.

---

## License

MIT © 2026 **Hazelhollow Labs (HAZELHOLLOW REUTERSKIOLD LLC)**.
