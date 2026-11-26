#!/usr/bin/env bash
# PreToolUse: block writes to .env files (except .env.example).
path=$(jq -r '.tool_input.file_path // empty')
name=$(basename "$path")
if [[ "$name" == .env* && "$name" != ".env.example" ]]; then
  echo "Blocked: $name holds secrets. Edit .env.example instead, or let the user edit .env." >&2
  exit 2
fi
exit 0
