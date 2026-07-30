#!/usr/bin/env bash
# Sync the live Claude Code session transcript (and all subagent/workflow
# transcripts) into the repo. Run before committing to refresh the snapshot.
set -euo pipefail

SESSION_ID="1aedb8b7-c1b6-45c6-9ce2-931b30a28115"
SRC="$HOME/.claude/projects/-home-tobias-Projects-QIP-submission"
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEST="$REPO_ROOT/transcript"

mkdir -p "$DEST"

# Main conversation transcript (JSONL: every user/assistant/tool message)
cp "$SRC/$SESSION_ID.jsonl" "$DEST/session.jsonl"

# Subagent + workflow transcripts (one JSONL per spawned agent)
if [ -d "$SRC/$SESSION_ID" ]; then
  rsync -a --delete "$SRC/$SESSION_ID/" "$DEST/session-agents/"
fi

echo "Transcript synced to $DEST ($(du -sh "$DEST" | cut -f1))"
