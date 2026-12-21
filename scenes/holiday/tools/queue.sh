#!/bin/bash
# queue.sh: render final clips one set at a time. Each line of queue.txt: page outdir 'shots'. Lines can be appended while it runs.
cd /home/user/wbt
while true; do
  line=$(head -1 queue.txt 2>/dev/null)
  if [ -z "$line" ]; then sleep 20; line=$(head -1 queue.txt 2>/dev/null); [ -z "$line" ] && break; fi
  sed -i 1d queue.txt
  echo "== $(date -u +%H:%M) $line" >> /tmp/queue.log
  eval "./finals.sh $line" >> /tmp/queue.log 2>&1
done
echo "== queue empty $(date -u +%H:%M)" >> /tmp/queue.log
