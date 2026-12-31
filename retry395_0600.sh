#!/usr/bin/env bash
cd "C:/Users/Administrator/WorkBuddy/2026-10-31-11-40-37/tvbox-probe" || exit 1
MSG="auto: 延迟重排 2027-01-01 06:00"
for i in 1 2 3 4; do
  echo "=== attempt $i $(date '+%H:%M:%S') ==="
  HEAD=$(gh api repos/Daiwangyang/tvbox-probe/git/refs/heads/main --jq .object.sha 2>/dev/null)
  echo "head=$HEAD"
  if [ -z "$HEAD" ]; then echo "HEAD_FETCH_FAIL"; sleep 5; continue; fi
  echo "$HEAD" > "head395_${i}.txt"
  python mirror.py "$HEAD" "$MSG" > "mirror395_${i}.log" 2>&1
  RC=$?
  echo "rc=$RC"
  tail -c 400 "mirror395_${i}.log"
  echo
  if [ $RC -eq 0 ]; then echo "PUSH_OK attempt=$i"; exit 0; fi
  if [ $i -lt 4 ]; then sleep 10; fi
done
echo "PUSH_FAILED_ALL"
exit 1
