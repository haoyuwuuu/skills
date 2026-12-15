#!/usr/bin/env bash
# Link the skills in skills/ into the folders where Claude Code, Codex and
# Gemini CLI look for personal skills. The links point back into this repo, so
# an edit here shows up everywhere at once. Run it again after adding or
# renaming a skill.
#
#   scripts/install.sh                  link for claude, codex and gemini
#   scripts/install.sh claude codex     link for the named tools only
#   scripts/install.sh --uninstall      remove the links that point into this repo
#   scripts/install.sh --dry-run ...    show what would change, change nothing
#   scripts/install.sh --force ...      also replace links that point elsewhere
#
# Claude Code reads ~/.claude/skills. Codex reads ~/.agents/skills, which
# Gemini CLI also reads (as an alias of ~/.gemini/skills), so those two share
# one set of links.

set -euo pipefail

repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)"
skills="$repo/skills"

usage() { awk 'NR > 1 && /^#/ { sub(/^# ?/, ""); print; next } NR > 1 { exit }' "${BASH_SOURCE[0]}"; }

mode=install dry_run=0 force=0 tools=""
for arg in "$@"; do
  case "$arg" in
    claude | codex | gemini) case " $tools " in *" $arg "*) ;; *) tools="$tools $arg" ;; esac ;;
    --uninstall) mode=uninstall ;;
    -n | --dry-run) dry_run=1 ;;
    -f | --force) force=1 ;;
    -h | --help) usage; exit 0 ;;
    *) printf 'install.sh: unknown argument: %s\n\n' "$arg" >&2; usage >&2; exit 2 ;;
  esac
done
tools="${tools:-claude codex gemini}"

# Folders to link into; codex and gemini share one.
targets=()
for tool in $tools; do
  case "$tool" in
    claude) dir="$HOME/.claude/skills" ;;
    *) dir="$HOME/.agents/skills" ;;
  esac
  case " ${targets[*]+${targets[*]}} " in *" $dir "*) ;; *) targets+=("$dir") ;; esac
done

if [ "$mode" = install ]; then
  if command -v python3 > /dev/null 2>&1; then
    if ! report="$(python3 "$repo/scripts/validate.py" "$skills"/*/ 2>&1)"; then
      printf '%s\n\nNothing linked: fix the errors above first.\n' "$report" >&2
      exit 1
    fi
  else
    echo "python3 not found, so the skills were not validated." >&2
  fi
fi

run() { [ "$dry_run" = 1 ] || "$@"; }
say() { printf '  %-7s %s\n' "$1" "$2"; }
[ "$dry_run" = 0 ] || echo "Dry run: nothing will change."

for target in "${targets[@]}"; do
  case "$target" in "$HOME"/*) echo "~${target#"$HOME"}" ;; *) echo "$target" ;; esac

  if [ "$mode" = uninstall ]; then
    removed=0
    for link in "$target"/*; do
      [ -L "$link" ] || continue
      case "$(readlink "$link")" in
        "$skills"/*) run rm "$link"; say remove "$(basename "$link")"; removed=$((removed + 1)) ;;
      esac
    done
    [ "$removed" -gt 0 ] || say "" "(no links into this repo)"
    continue
  fi

  run mkdir -p "$target"
  for dir in "$skills"/*/; do
    dir="${dir%/}"
    [ -f "$dir/SKILL.md" ] || continue
    name="$(basename "$dir")"
    link="$target/$name"
    if [ -L "$link" ]; then
      current="$(readlink "$link")"
      if [ "$current" = "$dir" ]; then
        say ok "$name"
      elif [ ! -e "$link" ] || [ "$force" = 1 ]; then # -e is false for a broken link
        run ln -sfn "$dir" "$link"
        say relink "$name (was -> $current)"
      else
        say skip "$name: already links to $current (--force replaces it)"
      fi
    elif [ -e "$link" ]; then
      say skip "$name: a real folder is in the way; move it aside first"
    else
      run ln -s "$dir" "$link"
      say link "$name -> $dir"
    fi
  done
done

if [ "$mode" = install ] && [ "$dry_run" = 0 ]; then
  echo
  for tool in $tools; do
    case "$tool" in
      claude) echo "Claude Code: start a new session and type / to see the skills." ;;
      codex) echo "Codex: type \$ to mention a skill, or run /skills." ;;
      gemini) echo "Gemini CLI: run /skills reload in an open session." ;;
    esac
  done
fi
