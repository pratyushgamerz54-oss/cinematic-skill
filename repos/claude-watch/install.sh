#!/usr/bin/env bash
# Install the /watch skill. Defaults to project-local (.claude/skills/watch).
# Pass --global to also install into ~/.claude/skills/watch.

set -euo pipefail

REPO_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" &>/dev/null && pwd)"
GLOBAL=0
[[ "${1:-}" == "--global" ]] && GLOBAL=1

echo "==> Installing /watch skill"

# 1. Dependencies
need_install=()
command -v yt-dlp >/dev/null 2>&1 || need_install+=(yt-dlp)
command -v ffmpeg >/dev/null 2>&1 || need_install+=(ffmpeg)

if [[ ${#need_install[@]} -gt 0 ]]; then
  if command -v brew >/dev/null 2>&1; then
    echo "    installing: ${need_install[*]} (via brew)"
    brew install "${need_install[@]}"
  else
    echo "Missing: ${need_install[*]}"
    echo "Install them with your package manager (apt, dnf, pacman, brew) and re-run."
    exit 1
  fi
fi

# 2. Project-local skill: .claude/skills/watch/
LOCAL="$REPO_DIR/.claude/skills/watch"
mkdir -p "$LOCAL"
cp -R "$REPO_DIR/skill/." "$LOCAL/"
chmod +x "$LOCAL/watch.sh" "$LOCAL/lib/"*.sh
echo "    project-local: $LOCAL"

# 3. Optional global
if [[ "$GLOBAL" -eq 1 ]]; then
  TARGET="${HOME}/.claude/skills/watch"
  mkdir -p "$TARGET"
  cp -R "$REPO_DIR/skill/." "$TARGET/"
  chmod +x "$TARGET/watch.sh" "$TARGET/lib/"*.sh
  echo "    global:        $TARGET"
fi

# 4. .env
if [[ ! -f "$REPO_DIR/.env" && -f "$REPO_DIR/.env.example" ]]; then
  cp "$REPO_DIR/.env.example" "$REPO_DIR/.env"
  echo "    created .env (add your GROQ_API_KEY for Whisper fallback)"
fi

cat <<EOF

Installed.

Usage:
  cd $REPO_DIR
  claude
  # then in Claude Code:
  /watch https://www.youtube.com/watch?v=dQw4w9WgXcQ

The skill only loads when you run claude from inside this repo.
To make it available everywhere, re-run with: ./install.sh --global
EOF
