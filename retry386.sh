#!/usr/bin/env bash
cd "C:/Users/Administrator/WorkBuddy/2026-10-31-11-40-37/tvbox-probe" || exit 1
HEAD_INIT="50b8e452a140fb4bfeb08c3f058313cab60ea60d"
MSG="auto: 延迟重排 2026-12-30 21:00"
for i in 1 2 3 4; do
  echo "=== attempt $i ($(date '+%H:%M:%S')) msg=[$MSG] ==="
  if [ "$i" = "1" ]; then
    HEAD="$HEAD_INIT"
  else
    HEAD=""
    for j in 1 2 3 4 5; do
      HEAD=$(timeout 90 gh api repos/Daiwangyang/tvbox-probe/git/refs/heads/main --jq .object.sha 2>mirror386_head_$i.err)
      if [ -n "$HEAD" ]; then break; fi
      echo "  head fetch retry $j failed"
      sleep 5
    done
    if [ -z "$HEAD" ]; then
      echo "head fetch failed: $(cat mirror386_head_$i.err)"
      continue
    fi
  fi
  echo "head=$HEAD"
  python -u mirror.py "$HEAD" "$MSG" > "mirror386_$i.log" 2>&1
  RC=$?
  echo "attempt $i rc=$RC ($(date '+%H:%M:%S'))"
  tail -4 "mirror386_$i.log"
  if [ "$RC" = "0" ] && grep -q "^pushed " "mirror386_$i.log"; then
    echo "PUSH_OK attempt $i"
    exit 0
  fi
  sleep 10
done
echo "ALL_ATTEMPTS_FAILED"
exit 1
