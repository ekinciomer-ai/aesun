#!/bin/bash
# Drive'a taşınmış bir videoyu yerine geri getirir: medya_geri.sh <kod>  (drive_arsiv.json kaydından)
set -eu
k="$1"; M=/opt/aesun/havuz/drive_arsiv.json
python3 - "$M" "$k" <<'P' | while IFS='|' read -r yerel drive; do rclone --config /opt/aesun/drive/rclone.conf copyto "$drive" "$yerel" --checksum && echo "geri geldi: $yerel"; done
import json,sys
m=json.load(open(sys.argv[1]))
for y,v in m.items():
    if y.endswith("/"+sys.argv[2]+".mp4"): print(y+"|"+v["drive"])
P
