#!/usr/bin/env bash
set -euo pipefail

MODE="${1:-antigravity}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

case "$MODE" in
  antigravity)
    TARGET="${HOME}/.gemini/config/skills"
    ;;
  local)
    TARGET="${PWD}/.agents/skills"
    ;;
  *)
    echo "Usage: ./install.sh [antigravity|local]"
    exit 1
    ;;
esac

mkdir -p "$TARGET"
for skill_dir in "${SCRIPT_DIR}/skills/"*; do
  if [ -d "$skill_dir" ] && [ -f "${skill_dir}/SKILL.md" ]; then
    name="$(basename "$skill_dir")"
    rm -rf "${TARGET}/${name}"
    cp -R "$skill_dir" "${TARGET}/${name}"
    echo "Installed skill: ${name} -> ${TARGET}/${name}"
  fi
done
echo "Done! Restart or refresh your agent session to pick up newly installed skills."
