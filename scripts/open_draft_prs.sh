#!/bin/sh
# Open one pull request per new draft folder. Used by the produce workflow.
#   scripts/open_draft_prs.sh <base-branch> <idea-file>
# Needs: git identity configured, GH_TOKEN with pull-requests: write.
set -eu
base="$1"; idea="$2"
cd "$(dirname "$0")/.."
new=$(git status --porcelain --untracked-files=all content/drafts | awk '{print $2}' | cut -d/ -f3 | sort -u)
[ -z "$new" ] && { echo "no new drafts"; exit 0; }
for slug in $new; do
  dir="content/drafts/$slug"
  [ -f "$dir/meta.yaml" ] || { echo "skip $slug: no meta.yaml"; continue; }
  status=$(sed -n 's/^status: *//p' "$dir/meta.yaml" | head -1)
  title=$(sed -n 's/^title: *//p' "$dir/meta.yaml" | head -1 | sed 's/^"//; s/"$//')
  branch="draft/$slug"
  if git ls-remote --exit-code --heads origin "$branch" >/dev/null 2>&1; then
    echo "skip $slug: branch $branch already exists"; continue
  fi
  git switch -q -c "$branch" "origin/$base"
  git add "$dir"
  git commit -q -m "Draft: $title"
  git push -q -u origin "$branch"
  {
    echo "Idea: \`$idea\` · status: **$status**"
    echo
    echo "**Merge** = approved for the calendar. **Comment \`/revise <what to change>\`** = the agent rewrites. **Close** = drop it."
    echo "Publishing stays manual: after posting, run \`python3 scripts/mark_published.py $slug --url <link>\`."
    echo
    echo "## Post"
    echo
    for f in "$dir"/post*.md; do
      [ -f "$f" ] || continue
      echo "**$(basename "$f")**"; echo; echo '````markdown'; cat "$f"; echo '````'; echo
    done
    if [ -f "$dir/factcheck.md" ]; then echo "## Fact-check"; echo; cat "$dir/factcheck.md"; echo; fi
    if [ -f "$dir/visual.md" ]; then echo "## Visual"; echo; cat "$dir/visual.md"; fi
  } > /tmp/pr-body.md
  if [ "$status" = "factcheck-failed" ]; then
    gh pr create --draft --base "$base" --head "$branch" --title "❌ Fact-check failed: $title" --body-file /tmp/pr-body.md
  else
    gh pr create --base "$base" --head "$branch" --title "Draft: $title" --body-file /tmp/pr-body.md
  fi
  git switch -q "$base"
done
