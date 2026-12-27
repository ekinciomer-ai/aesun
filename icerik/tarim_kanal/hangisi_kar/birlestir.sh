cd /home/claude/kar; for i in 0 1 2 3 4 5 6 7 8 9; do echo "file 'p$i.mp4'"; done > l.txt
ffmpeg -v error -y -f concat -safe 0 -i l.txt -i ses.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart -shortest "$1"
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv=p=0 "$1"; ls -la "$1"
ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -vf "blackdetect=d=0.1,freezedetect=n=-60dB:d=1" -f null - 2>&1 | grep -E "I:|Peak:|black_start|freeze_start" | tail -5
