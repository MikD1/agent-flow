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

add_bash_path() {
  local file="$1" marker='# agent-flow: add ~/.local/bin to PATH for bk'
  if [ -f "$file" ] && grep -Fqx "$marker" "$file"; then
    return
  fi
  if {
    printf '\n%s\n' "$marker"
    cat <<'EOF'
case ":${PATH-}:" in
  *":$HOME/.local/bin:"*) ;;
  *) export PATH="${PATH:+$PATH:}$HOME/.local/bin" ;;
esac
EOF
  } >> "$file"; then
    echo "updated $file"
  else
    echo "could not update $file: add $BIN_DIR to PATH there to use bk" >&2
  fi
}

install_bk() {
  local profile candidate hint
  mkdir -p "$BIN_DIR"
  link "$REPO/skills/af-backlog/scripts/bk" "$BIN_DIR/bk"
  if [[ ! "$BIN_DIR/bk" -ef "$REPO/skills/af-backlog/scripts/bk" ]]; then
    return
  fi
  case "${SHELL:-}" in
    bash|*/bash)
      add_bash_path "$HOME/.bashrc"
      profile="$HOME/.profile"
      for candidate in "$HOME/.bash_profile" "$HOME/.bash_login"; do
        if [[ -f "$candidate" && -r "$candidate" ]]; then
          profile="$candidate"
          break
        fi
      done
      add_bash_path "$profile"
      hint=$'To use bk in this terminal, run:\n  export PATH="$PATH:$HOME/.local/bin"'
      ;;
    *) hint="Add $BIN_DIR to your shell's PATH to use bk, or run \"$BIN_DIR/bk\" directly." ;;
  esac
  if [[ ":$PATH:" != *":$BIN_DIR:"* ]]; then
    printf '%s\n' "$hint" >&2
  fi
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
