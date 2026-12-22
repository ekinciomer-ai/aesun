#!/bin/bash
# Tarım Lab uzun 01: videoyu geçici tl01-video dalından sunucuya alır (/opt/aesun/video_bekleyen/tl01_uzun.mp4)
set -euo pipefail
mkdir -p /opt/aesun/video_bekleyen
curl -fsSL -o /opt/aesun/video_bekleyen/tl01_uzun.mp4.tmp https://raw.githubusercontent.com/ekinciomer-ai/aesun/2e2ab12a1633ae0aeb7509b6d773be6efb9b90b7/tl01_uzun.mp4
mv /opt/aesun/video_bekleyen/tl01_uzun.mp4.tmp /opt/aesun/video_bekleyen/tl01_uzun.mp4
ls -la /opt/aesun/video_bekleyen/tl01_uzun.mp4 | awk '{print "NOT: video boyutu", $5}'
sha256sum /opt/aesun/video_bekleyen/tl01_uzun.mp4 | cut -c1-16 | sed 's/^/NOT: ozet /'
