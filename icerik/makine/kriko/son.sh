# ham.mp4 hazırken: iki parçada çizer, birleştirir
cd /home/claude/w; U=/home/claude/aesun/icerik/makine/ust.py
A=0 B=814 python3 $U ham.mp4 nokta.json alt.json ses.wav g1.mp4 & A=814 B=1627 python3 $U ham.mp4 nokta.json alt.json ses.wav g2.mp4 & wait
printf "file 'g1.mp4'\nfile 'g2.mp4'\n" > g.txt; ffmpeg -loglevel error -y -f concat -safe 0 -i g.txt -i ses.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -movflags +faststart -shortest "Hidrolik Kriko Hibrit.mp4"; ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height,nb_frames -of csv=p=0 "Hidrolik Kriko Hibrit.mp4"
