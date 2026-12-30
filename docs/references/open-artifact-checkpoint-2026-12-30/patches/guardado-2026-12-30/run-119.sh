#!/usr/bin/env bash
S="$1"
(cd /home/user/wt-119 && npm ci --ignore-scripts --no-audit --no-fund >/dev/null 2>&1; echo "npm ci=$?")
cd /home/user/wt-119 && timeout 3300 agy --sandbox --mode auto --add-dir /home/user/wt-775-before --add-dir /mnt/project-files/telas/119 --add-dir "$S" -p "$(cat $S/prompt-119.txt)" </dev/null > $S/agy-119.log 2>&1
echo "agy rc=$?"; git -C /home/user/wt-119 status --short | head -30; ls /mnt/project-files/telas/119/
