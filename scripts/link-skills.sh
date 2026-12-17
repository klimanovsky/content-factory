#!/bin/sh
# Make skills/ visible to every agent that reads project skills.
#   Claude Code   .claude/skills
#   Codex         .agents/skills
#   Copilot       .github/skills
#   Cursor        .cursor/skills
# Symlinks by default; pass --copy where symlinks don't work (e.g. Windows without dev mode).
set -e
cd "$(dirname "$0")/.."
mode=link
[ "$1" = "--copy" ] && mode=copy
for dir in .claude .agents .github .cursor; do
  mkdir -p "$dir"
  rm -rf "$dir/skills"
  if [ "$mode" = copy ]; then
    cp -R skills "$dir/skills"
  else
    ln -s ../skills "$dir/skills"
  fi
  echo "$dir/skills -> skills ($mode)"
done
# Subagents (Claude Code reads .claude/agents/)
mkdir -p .claude
rm -rf .claude/agents
if [ "$mode" = copy ]; then cp -R agents .claude/agents; else ln -s ../agents .claude/agents; fi
echo ".claude/agents -> agents ($mode)"
