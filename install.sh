#!/usr/bin/env bash
# Install agent-flow for every agent on this machine by symlinking the skills
# into the user-level skill folders and bk into ~/.local/bin.
#
#   ./install.sh              install skills and bk (re-run after moving the repo)
#   ./install.sh --bk         install only bk, e.g. when skills are copied into projects
#   ./install.sh --uninstall  remove the symlinks
#
# Claude Code reads ~/.claude/skills. Codex, Gemini CLI, Cursor, opencode and
# Copilot read ~/.agents/skills. Updating is `git pull` in this repo.
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIRS=("$HOME/.claude/skills" "$HOME/.agents/skills")
BIN_DIR="$HOME/.local/bin"

ours() { # ours <link> <source>: the link points into this repo or to an agent-flow copy elsewhere
  local current
  current="$(readlink "$1")"
  [[ "$current" == "$REPO"/* ]] || [[ "$current" == */"${2#"$REPO"/}" ]]
}

link() { # link <source> <target>
  local source="$1" target="$2"
  if [ -L "$target" ]; then
    if [ -e "$target" ] && ! ours "$target" "$source"; then
      echo "skip $target: a symlink to $(readlink "$target") already exists" >&2
      return
    fi
  elif [ -e "$target" ]; then
    echo "skip $target: already exists" >&2
    return
  fi
  ln -sfn "$source" "$target"
  echo "linked $target"
}

unlink_ours() { # unlink_ours <target>
  local target="$1"
  if [ -L "$target" ] && [[ "$(readlink "$target")" == "$REPO"/* ]]; then
    rm "$target"
    echo "removed $target"
  fi
}

install_bk() {
  mkdir -p "$BIN_DIR"
  link "$REPO/skills/af-backlog/scripts/bk" "$BIN_DIR/bk"
  case ":$PATH:" in
    *":$BIN_DIR:"*) ;;
    *) echo "note: $BIN_DIR is not on PATH; add it to use bk directly" >&2 ;;
  esac
}

case "${1:-}" in
  "")
    for dir in "${SKILL_DIRS[@]}"; do
      mkdir -p "$dir"
      for skill in "$REPO"/skills/*/; do
        link "${skill%/}" "$dir/$(basename "$skill")"
      done
    done
    install_bk
    ;;
  --bk)
    install_bk
    ;;
  --uninstall)
    for dir in "${SKILL_DIRS[@]}"; do
      for skill in "$REPO"/skills/*/; do
        unlink_ours "$dir/$(basename "$skill")"
      done
    done
    unlink_ours "$BIN_DIR/bk"
    ;;
  *)
    echo "usage: $0 [--bk | --uninstall]" >&2
    exit 2
    ;;
esac
