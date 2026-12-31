#!/bin/bash
cd "C:/Users/Administrator/WorkBuddy/2026-10-31-11-40-37/tvbox-probe" || exit 1
MSG="auto: 延迟重排 2027-01-01 00:00"
for i in 1 2 3 4; do
  echo "=== attempt $i $(date '+%H:%M:%S') ==="
  head=""
  for j in 1 2 3; do
    head=$(gh api repos/Daiwangyang/tvbox-probe/git/refs/heads/main --jq .object.sha 2>>"mirror393_${i}_head.err")
    if [ -n "$head" ]; then break; fi
    echo "head fetch retry $j failed"
    sleep 5
  done
  echo "head=$head"
  if [ -z "$head" ]; then
    echo "attempt $i: cannot fetch head"
    continue
  fi
  echo "$head" > head393_${i}.txt
  python mirror.py "$head" "$MSG" > "mirror393_${i}.log" 2>&1
  rc=$?
  echo "attempt $i rc=$rc $(date '+%H:%M:%S')"
  tail -5 "mirror393_${i}.log"
  if [ $rc -eq 0 ] && grep -q "^pushed " "mirror393_${i}.log"; then
    echo "SUCCESS attempt $i"
    exit 0
  fi
done
echo "ALL_FAILED"
exit 1
