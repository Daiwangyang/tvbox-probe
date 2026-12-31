#!/usr/bin/env bash
cd "C:/Users/Administrator/WorkBuddy/2026-10-31-11-40-37/tvbox-probe" || exit 1
HEAD_INIT="6b633045f4aab783cc467aa580a7b9a3a892f999"
MSG="auto: 延迟重排 2026-12-31 09:18"
for i in 1 2 3 4; do
  echo "=== attempt $i ($(date '+%H:%M:%S')) msg=[$MSG] ==="
  if [ "$i" = "1" ]; then
    HEAD="$HEAD_INIT"
  else
    HEAD=""
    for j in 1 2 3 4 5; do
      HEAD=$(timeout 90 gh api repos/Daiwangyang/tvbox-probe/git/refs/heads/main --jq .object.sha 2>mirror0918_head_$i.err)
      if [ -n "$HEAD" ]; then break; fi
      echo "  head fetch retry $j failed"
      sleep 5
    done
    if [ -z "$HEAD" ]; then
      echo "head fetch failed: $(cat mirror0918_head_$i.err)"
      continue
    fi
  fi
  echo "head=$HEAD"
  python -u mirror.py "$HEAD" "$MSG" > "mirror0918_$i.log" 2>&1
  RC=$?
  echo "attempt $i rc=$RC ($(date '+%H:%M:%S'))"
  tail -4 "mirror0918_$i.log"
  if [ "$RC" = "0" ] && grep -q "^pushed " "mirror0918_$i.log"; then
    echo "PUSH_OK attempt $i"
    exit 0
  fi
  sleep 10
done
echo "ALL_ATTEMPTS_FAILED"
exit 1
