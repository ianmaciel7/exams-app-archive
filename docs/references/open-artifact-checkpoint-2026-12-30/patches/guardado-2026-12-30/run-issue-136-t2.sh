#!/usr/bin/env bash
S=/tmp/claude-0/-home-user/0f404aef-8179-537a-b7f0-4cf40edd70c0/scratchpad/fila; W=/home/user/wt-issue-136-t2
cd /home/user/open-artifact && git fetch -q origin main && git worktree add -q --detach $W origin/main
(cd $W && npm ci --ignore-scripts --no-audit --no-fund >/dev/null 2>&1; echo "npm ci=$?"); mkdir -p /mnt/project-files/telas/issue-136-t2
cd $W && timeout 3300 agy --sandbox --mode auto --add-dir /home/user/wt-775-before --add-dir /mnt/project-files/telas/issue-136-t2 --add-dir $S -p "$(cat $S/prompt-issue-136-t2.txt)" </dev/null > $S/agy-issue-136-t2.log 2>&1
echo "agy rc=$?"; cd $W && git add -N . && git diff > /mnt/project-files/fila-codex/issue-136-t2.patch && git reset -q; git status --short | head -30
python3 -I -c "
s=open('$S/agy-issue-136-t2.log').read(); j=s.find('[agent-proxy]'); s=s[:j if j>0 else None].replace('file://$W/',''); i=s.rfind('REPORT'); i=i if i>0 else max(0,len(s)-7000)
open('/mnt/project-files/fila-codex/issue-136-t2.md','w').write('# issue-136-t2\n\nWritten by Antigravity (Gemini). Patch: fila-codex/issue-136-t2.patch (git apply on main). Not re-run by Claude unless said elsewhere.\n\n'+s[i:])"
