---
name: hd-promo-poster-kit
description: Generate pixel-perfect high-definition e-commerce product covers (1000x1000), social feed posters (1080x1350), and profile cover banners (1200x900) directly from JSON data using HTML/CSS and headless Chrome/Chromium. Use when creating sharp bilingual or CJK promotional posters without Canva, Figma, or blurry AI-generated text.
---

# HD Promo Poster Kit Skill

AI image generators often distort fine Chinese/English pricing tables and crisp badge layouts. This skill renders exact HTML/CSS cards at native retina resolution via headless Chrome/Chromium so every digit, price badge, and headline is razor-sharp.

## Supported Canvas Sizes

| Preset | Dimensions | Best For |
|---|---|---|
| `square` | `1000×1000` | Marketplace covers (Xianyu, Shopee, Shopify, Gumroad) |
| `feed` | `1080×1350` | Social feed posters (WeChat Moments, Instagram, Xiaohongshu) |
| `banner` | `1200×900` | Profile cover headers & landing page hero cards |

## Usage

Create a JSON spec (or pass inline path) and run `scripts/render_poster.py`:

```bash
python3 scripts/render_poster.py \
  --spec sample_spec.json \
  --preset square \
  --output cover.png
```

### Example JSON Spec
```json
{
  "badge": "TRANSPARENT PRICING",
  "title": "DramaSub Studio Pro",
  "subtitle": "Local AI Short-Drama Translator & Soft Subtitle Blur Engine",
  "theme": "navy_gold",
  "items": [
    {"label": "Local Whisper ASR", "value": "Zero SaaS Fees"},
    {"label": "Soft Blur Mask", "value": "No Face Cropping"},
    {"label": "Apple / NVIDIA GPU", "value": "Batch Export"}
  ],
  "footer": "MIT Open-Core CLI + Pro Studio Bundle · One-Time License"
}
```

## Visual Quality Gate
After rendering any poster, ALWAYS inspect the output PNG visually to confirm:
1. Zero text clipping at the bottom edge.
2. No awkward 1-character orphan line wraps on headlines.
3. High contrast between price badges and background.
