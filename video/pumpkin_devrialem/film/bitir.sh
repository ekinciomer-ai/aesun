cd /home/claude/p7
I=$(ffmpeg -hide_banner -i mix2.wav -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk '{print $2}'); G=$(echo "-14 - ($I)" | bc)
ffmpeg -loglevel error -y -i mix2.wav -af "volume=${G}dB,alimiter=limit=0.76:level=false" -ar 48000 mas.wav
for i in 0 1 2 3 4 5 6 7; do echo "file f_$i.mp4"; done > l.txt
ffmpeg -loglevel error -y -f concat -safe 0 -i l.txt -i mas.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 21 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -c:a aac -b:a 224k -movflags +faststart -shortest Pumpkin_80_Gunde_Devrialem_FILM_TR.mp4
ffprobe -v error -show_entries stream=codec_type,nb_frames,duration,width,height -of csv=p=0 Pumpkin_80_Gunde_Devrialem_FILM_TR.mp4; ls -la Pumpkin_80_Gunde_Devrialem_FILM_TR.mp4
ffmpeg -hide_banner -i Pumpkin_80_Gunde_Devrialem_FILM_TR.mp4 -vf blackdetect=d=0.15:pix_th=0.06 -af ebur128=peak=true -f null - 2>&1 | grep -E "black_start|I:|Peak:" | tail -8
