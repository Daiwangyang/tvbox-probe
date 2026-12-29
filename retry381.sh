#!/usr/bin/env bash
cd "C:/Users/Administrator/WorkBuddy/2026-10-31-11-40-37/tvbox-probe" || exit 1
for i in 1 2 3 4; do
  MSG="auto: 延迟重排 $(date '+%Y-%m-%d %H:%M')"
  echo "=== attempt $i ($(date '+%H:%M:%S')) msg=[$MSG] ==="
  HEAD=$(timeout 90 gh api repos/Daiwangyang/tvbox-probe/git/refs/heads/main --jq .object.sha 2>mirror381_head_$i.err)
  if [ -z "$HEAD" ]; then
    echo "head fetch failed: $(cat mirror381_head_$i.err)"
    continue
  fi
  echo "head=$HEAD"
  python -u mirror.py "$HEAD" "$MSG" > "mirror381_$i.log" 2>&1
  RC=$?
  echo "attempt $i rc=$RC ($(date '+%H:%M:%S'))"
  tail -5 "mirror381_$i.log"
  if [ "$RC" = "0" ]; then
    echo "PUSH_OK attempt $i"
    exit 0
  fi
done
echo "ALL_ATTEMPTS_FAILED"
exit 1
