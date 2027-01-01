S=/tmp/claude-0/-home-user/0f404aef-8179-537a-b7f0-4cf40edd70c0/scratchpad/fila; W=/home/user/wt-776b; while [ $(pgrep -fc 'agy .*--sandbox') -ge 6 ]; do sleep 30; done
(cd $W && npm ci --ignore-scripts --no-audit --no-fund >/dev/null 2>&1; echo "npm ci=$?"); mkdir -p /mnt/project-files/telas/776/v2
cd $W && timeout 3000 agy --sandbox --mode auto --add-dir /mnt/project-files/telas/776 --add-dir $S -p "$(cat $S/prompt-776b.txt)" </dev/null > $S/agy-776b.log 2>&1
echo "agy rc=$?"; cd $W && git add -A -N . ; git diff HEAD > /mnt/project-files/fila-codex/passo-b-776.patch; git status --short | head -40; grep -rlE '^(<<<<<<<|>>>>>>>)' --include=*.md --include=*.ts --include=*.tsx . 2>/dev/null | grep -v node_modules | head
python3 -I -c "
s=open('$S/agy-776b.log').read(); j=s.find('[agent-proxy]'); s=s[:j if j>0 else None].replace('file://$W/',''); i=s.rfind('REPORT'); i=i if i>0 else max(0,len(s)-7000)
open('/mnt/project-files/fila-codex/passo-b-776.md','w').write('# Passo B (issue 776)\n\nWritten by Antigravity (Gemini) on current main. Patch: fila-codex/passo-b-776.patch. Not re-run by Claude.\n\n'+s[i:])"
