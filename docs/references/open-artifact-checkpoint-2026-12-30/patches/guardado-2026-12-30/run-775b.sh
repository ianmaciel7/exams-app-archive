#!/usr/bin/env bash
S="$1"
(cd /home/user/wt-775b && npm ci --ignore-scripts --no-audit --no-fund >/dev/null 2>&1; echo "npm ci=$?")
cd /home/user/wt-775b && timeout 3300 agy --sandbox --mode auto --add-dir /mnt/project-files/telas/775 --add-dir "$S" -p "$(cat $S/prompt-775b.txt)" </dev/null > $S/agy-775b.log 2>&1
echo "agy rc=$?"; git -C /home/user/wt-775b status --short | head -40; ls /mnt/project-files/telas/775/v2/
