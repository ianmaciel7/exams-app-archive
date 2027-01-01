#!/usr/bin/env bash
S="$1"
(cd /home/user/wt-tasks && npm ci --ignore-scripts --no-audit --no-fund >/dev/null 2>&1; echo "npm ci=$?")
cd /home/user/wt-tasks && timeout 3300 agy --sandbox --mode auto --add-dir /mnt/project-files/tarefas/patches --add-dir "$S" -p "$(cat $S/prompt-tasks.txt)" </dev/null > $S/agy-tasks.log 2>&1
echo "agy rc=$?"; cd /home/user/wt-tasks && git add -N . && git diff > /mnt/project-files/tarefas/patches/task-list-header.patch && git reset -q; git status --short | head -20; tail -c 1800 $S/agy-tasks.log > /mnt/project-files/tarefas/patches/task-list-header.md
