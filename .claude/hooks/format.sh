#!/usr/bin/env bash
# PostToolUse: format the edited file. Silently skips if formatters are missing.
path=$(jq -r '.tool_input.file_path // empty')
[[ -z "$path" || ! -f "$path" ]] && exit 0
root="${CLAUDE_PROJECT_DIR:-$(pwd)}"
case "$path" in
  *.py)
    if command -v ruff >/dev/null 2>&1; then
      ruff format -q "$path" && ruff check -q --fix "$path" || true
    fi ;;
  *.ts|*.tsx|*.css|*.json)
    prettier="$root/frontend/node_modules/.bin/prettier"
    [[ -x "$prettier" && "$path" == "$root/frontend/"* ]] && "$prettier" --write --log-level warn "$path" || true ;;
esac
exit 0
