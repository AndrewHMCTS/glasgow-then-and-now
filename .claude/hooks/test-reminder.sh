#!/usr/bin/env bash
# Stop: if source files changed but tests weren't touched, print a gentle reminder (non-blocking).
cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0
changed=$(git status --porcelain 2>/dev/null | awk '{print $2}')
src=$(echo "$changed" | grep -E '^(backend/(app|ingest)|frontend/src)/' | grep -vE '(tests?/|\.test\.)' || true)
if [[ -n "$src" ]]; then
  echo "Reminder: source changed. Run 'docker compose run --rm api pytest' and 'cd frontend && npm test' before committing." >&2
fi
exit 0
