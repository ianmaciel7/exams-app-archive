#!/usr/bin/env bash
set -u
D="$1"; export PATH="$HOME/.local/bin:$PATH"
cd /home/user/wt-main
cat > $D/prompt-774.txt <<EOF
Independent read-only review of pull request 774 in the public repository ianmaciel7/open-artifact. You did not write it (Codex did). The current directory is main; the diff is in $D/pr-774.diff. Read AGENTS.md first. Do not edit files, do not use the network or git writes.
Review packages/daemon/src/link.ts around followsRequests and every caller, and the new test packages/daemon/test/remote-follows.test.ts as shown in the diff. Look for: a rejected promise cached forever, unhandled rejections, a stale entry surviving reconnect or sign-in, until=Infinity leaking, races between two connections, behaviour change for callers, test that does not really prove the claim.
Write $D/review-774.md in English, max 40 lines: findings first, ordered by severity, each with file:line and a concrete failing scenario; then what you checked and what you did not. If there are no findings say so plainly. No personal data, no local absolute paths.
EOF
timeout 1500 agy --sandbox --mode auto --add-dir $D -p "$(cat $D/prompt-774.txt)" </dev/null > $D/agy-774.log 2>&1; echo "774 rc=$? $(date -u +%T)"
for n in 393 389 136 121 126; do
cat > $D/prompt-issue-$n.txt <<EOF
Read-only triage of issue $n in the public repository ianmaciel7/open-artifact. The current directory is main as of today, with full git history. Do not edit repository files, do not use the network, no git writes.
Inputs: $D/issue-$n.json (the issue) and $D/issue-$n-comments.json (its latest comments, oldest first).
Compare what the issue asks with what main contains today (read the code, docs and git log; merge commits name their pull request as "(#N)").
Write $D/triage-$n.md in English, max 35 lines, as a comment ready to post on the issue, with exactly three lists:
1. Done on main (each item with the pull request number that did it, taken from git log; say "not found in git log" if unsure).
2. Still missing (concrete, checked against the code; name the file or area).
3. One to three small, independent next slices that nobody has claimed in the comments (each: scope in one sentence, files, how it would be tested). If another agent has claimed a piece, name who and leave it out of this list.
If everything asked is done, say so and recommend closing. Be specific and do not guess: mark anything you could not verify. No personal data, no local absolute paths.
EOF
timeout 1500 agy --sandbox --mode auto --add-dir $D -p "$(cat $D/prompt-issue-$n.txt)" </dev/null > $D/agy-issue-$n.log 2>&1; echo "$n rc=$? $(date -u +%T) $(wc -c < $D/triage-$n.md 2>/dev/null)"
done
echo fim
