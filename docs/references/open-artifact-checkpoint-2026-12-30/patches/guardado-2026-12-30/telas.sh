#!/usr/bin/env bash
# Para cada pedido: baixa dados, cria worktrees (antes = base comum com a main, depois = head), instala, e passa ao Codex.
set -u
D="$1"; shift
R=repos/ianmaciel7/open-artifact
cd /home/user/open-artifact
for n in "$@"; do
  echo "== $n $(date -u +%T)"
  gh api $R/pulls/$n > $D/pr-$n.json || continue
  ref=$(jq -r .head.ref $D/pr-$n.json)
  git fetch -q origin main "$ref" || { echo "fetch falhou $n"; continue; }
  head=$(git rev-parse FETCH_HEAD 2>/dev/null); head=$(jq -r .head.sha $D/pr-$n.json)
  base=$(git merge-base origin/main "$head")
  rm -rf /home/user/wt-before /home/user/wt-after; git worktree prune
  git worktree add -q --detach /home/user/wt-before "$base" && git worktree add -q --detach /home/user/wt-after "$head" || continue
  for w in before after; do (cd /home/user/wt-$w && npm ci --ignore-scripts --no-audit --no-fund >/dev/null 2>&1; echo "npm ci $w=$?"); done
  out=/mnt/project-files/telas/$n; mkdir -p "$out"
  jq -r '"Title: "+.title+"\n\n"+(.body//"")' $D/pr-$n.json > $D/pr-$n-body.md
  cat > $D/prompt-telas-$n.txt <<EOF
Take before/after screenshots for pull request $n of the public repository ianmaciel7/open-artifact.
- /home/user/wt-before is the merge base with main (before). /home/user/wt-after is the pull request head (after). Both have node_modules installed (npm ci --ignore-scripts). The current directory is wt-after.
- The pull request title and description are in $D/pr-$n-body.md; its "How to see it" section says which page and clicks show the change. Read AGENTS.md ("Appearance preservation").
- Build what is needed in each tree (see AGENTS.md "Essential commands"; prefer partial builds), run it on localhost, and capture the same screen(s) in both trees with Playwright (require('playwright') works from any directory; chromium.launch() needs no options; do NOT install playwright or browsers). Same viewport (1440x900, deviceScaleFactor 2) and same theme for before and after. If the change has a mobile layout, also 390x844.
- Save PNG files as $out/antes-<name>.png and $out/depois-<name>.png, and write $out/LEIAME.md (Portuguese, short): which screens, viewport, theme, commit SHAs (short), and anything you could not capture and why.
- Do not commit, push, or edit tracked files. Do not use GitHub or any remote service; localhost only. Stop any server you start. No personal data in the files.
Finish by printing the list of files written.
EOF
  (cd /home/user/wt-after && timeout 2400 codex exec --sandbox workspace-write -c sandbox_workspace_write.network_access=true --add-dir /home/user/wt-before --add-dir "$out" --add-dir $D "$(cat $D/prompt-telas-$n.txt)" </dev/null > $D/codex-telas-$n.log 2>&1; echo "codex $n rc=$?")
  ls -la "$out" | tail -n +2 | cut -c1-100
done
rm -rf /home/user/wt-before /home/user/wt-after; git worktree prune
echo "== fim $(date -u +%T)"
