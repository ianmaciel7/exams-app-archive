#!/usr/bin/env bash
S="$1"
(cd /home/user/wt-136 && npm ci --ignore-scripts --no-audit --no-fund >/dev/null 2>&1; echo "npm ci=$?")
cd /home/user/wt-136 && timeout 2700 agy --sandbox --mode auto --add-dir "$S" -p "$(cat $S/prompt-136.txt)" </dev/null > $S/agy-136.log 2>&1
echo "agy rc=$?"; git -C /home/user/wt-136 status --short | head -20
