#!/bin/bash
# Paced transcript pull per /Volumes/Fulcrum/Develop/yttranscript/AGENTS.md
# One video per call; stop on 42/43; batches of 10 with long pauses.
PROJ="$HOME/Documents/YouTube-transcripts/eztrades-930"
REPO="/Volumes/Fulcrum/Develop/yttranscript"
PY="$REPO/.venv/bin/python3"
QUEUE="$PROJ/queue.tsv"
MAN="$PROJ/manifest.csv"
STATUS="$PROJ/STATUS.txt"
mkdir -p "$PROJ/transcripts" "$PROJ/raw" "$HOME/Documents/YouTube-transcripts/ytt"
[ -f "$MAN" ] || echo "video_id,tier,status,tool,last_attempt,error,file" > "$MAN"
log(){ echo "[$(date '+%Y-%m-%d %H:%M:%S %Z')] $*"; }
setstatus(){ echo "$1 | $(date '+%Y-%m-%d %H:%M:%S %Z') | $2" > "$STATUS"; log "STATUS $1 $2"; }
row(){ echo "$1,$2,$3,ytt,$(date -u +%Y-%m-%dT%H:%M:%SZ),\"$4\",$5" >> "$MAN"; }

[ -d "$REPO" ] || { setstatus STOPPED "Fulcrum not mounted"; exit 1; }
setstatus RUNNING "started"
fetched=0; core_bad=0; cap_raised=0
while IFS=$'\t' read -r vid tier title; do
  [ -z "$vid" ] && continue
  if grep -q "^$vid,.*,pulled," "$MAN"; then log "skip $vid (already pulled)"; continue; fi
  # raise cap only once core finished cleanly
  if [ "$tier" != "core" ] && [ $cap_raised -eq 0 ]; then
    if [ $core_bad -eq 0 ]; then export YTTRANSCRIPT_DAILY_CAP=80; log "core clean -> daily cap 80"; else log "core had errors -> keep default cap"; fi
    cap_raised=1
  fi
  # batch pause after every 10 fetches
  if [ $fetched -gt 0 ] && [ $((fetched % 10)) -eq 0 ]; then
    p=$((600 + RANDOM % 300)); log "batch pause ${p}s"; sleep $p
  fi
  attempt=0
  while :; do
    out="$HOME/Documents/YouTube-transcripts/ytt/$(date -u +%Y%m%d-%H%M%S)_${vid}.md"
    log "fetch $tier $vid :: $title"
    (cd "$REPO" && "$PY" transcribe_and_merge.py "https://www.youtube.com/watch?v=$vid" "$PROJ/raw/$vid" --markdown-out "$out") 2>&1
    rc=$?
    if [ $rc -eq 44 ] && [ $attempt -eq 0 ]; then attempt=1; log "pacing 44, sleep 300 then one retry"; sleep 300; continue; fi
    break
  done
  fetched=$((fetched+1))
  case $rc in
    0)
      sz=$(stat -f%z "$out" 2>/dev/null || echo 0)
      if [ "$sz" -lt 2000 ]; then row "$vid" "$tier" failed "stub ${sz} bytes" "$out"; [ "$tier" = core ] && core_bad=$((core_bad+1))
      else cp "$out" "$PROJ/transcripts/$vid.md"; row "$vid" "$tier" pulled "" "transcripts/$vid.md"; fi ;;
    2) row "$vid" "$tier" failed "no captions (exit 2)" "" ;;
    42) row "$vid" "$tier" failed "BLOCKED exit 42" ""; setstatus BLOCKED "exit 42 on $vid; stop ~24h"; exit 42 ;;
    43) row "$vid" "$tier" failed "daily cap exit 43" ""; setstatus CAP "exit 43 on $vid; resume next UTC day"; exit 43 ;;
    *) row "$vid" "$tier" failed "exit $rc" ""; [ "$tier" = core ] && core_bad=$((core_bad+1)) ;;
  esac
  p=$((60 + RANDOM % 31)); log "sleep ${p}s"; sleep $p
done < "$QUEUE"
setstatus DONE "queue finished; pulled=$(grep -c ',pulled,' "$MAN") failed=$(grep -c ',failed,' "$MAN")"
