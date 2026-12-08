---
name: short-drama-localizer
description: Localize vertical short dramas and 9:16 social clips locally (Whisper ASR, ZH/KO/JA to EN/ES/PT translation, non-destructive soft blur mask over hardcoded bottom subtitles, styled 9:16 ASS burn-in, and lossless episode compilation). Use when a user wants to translate or batch-process vertical short videos locally without cloud fees.
---

# Short-Drama Localizer Skill

## Setup
Install the companion MIT open-source CLI (`dramasub`):

```bash
pip install git+https://github.com/YOUR_GITHUB_USERNAME/dramasub.git
dramasub doctor
```

## Standard Localization Workflow

1. **Inspect Source Video**: Check whether hardcoded subtitles sit near the bottom `70%–90%` band.
2. **Run Localization with Non-Destructive Blur Mask**:
   ```bash
   dramasub translate input.mp4 \
     -o output_en.mp4 \
     --source zh \
     --target en \
     --blur-band \
     --blur-y 75 \
     --blur-h 15 \
     --theme yellow_gold
   ```
3. **Batch Process Full Season + Compile Highlights**:
   ```bash
   dramasub batch ./raw_episodes -o ./en_episodes --source zh --target en --blur-band --workers 2
   dramasub concat ./en_episodes -o ./en_episodes/season_compilation.mp4
   ```
4. **Visual Spot-Check**: Extract 1 mid-clip frame (`ffmpeg -ss 5 -i output_en.mp4 -vframes 1 check.png`) and inspect it to confirm no cropped faces, no overlapping source captions, and crisp readability.
