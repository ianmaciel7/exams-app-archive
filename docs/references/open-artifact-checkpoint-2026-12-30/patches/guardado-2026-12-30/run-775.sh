#!/usr/bin/env bash
S="$1"
for w in wt-775 wt-775-before; do (cd /home/user/$w && npm ci --ignore-scripts --no-audit --no-fund >/dev/null 2>&1; echo "npm ci $w=$?"); done
cd /home/user/wt-775 && timeout 3300 agy --sandbox --mode auto --add-dir /home/user/wt-775-before --add-dir /mnt/project-files/telas/775 --add-dir "$S" -p "$(cat $S/prompt-775.txt)" </dev/null > $S/agy-775.log 2>&1
echo "agy rc=$?"; git -C /home/user/wt-775 status --short | head -40; ls /mnt/project-files/telas/775/
