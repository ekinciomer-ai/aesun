# sesdegis.sh video ses cikti : görüntüye dokunmadan ses değiştirir
ffmpeg -y -v error -i $1 -i $2 -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $3
