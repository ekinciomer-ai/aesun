#!/bin/bash
# Salt okunur: rclone Drive yetki kapsamını (scope) ve kök klasör ayarının olup olmadığını yazar; hesap/kimlik yazmaz.
C=/opt/aesun/drive/rclone.conf
echo "NOT: scope: $(grep -E '^scope' $C | head -1 | cut -d= -f2 | tr -d ' ')"
echo "NOT: root_folder_id ayarlı mı: $(grep -qE '^root_folder_id *= *[^ ]' $C && echo evet || echo hayir)"
echo "NOT: EÇED klasörü (kimlikle) dosya sayısı: $(timeout 120 rclone --config $C --drive-root-folder-id 1KTwZCXwoPmq_4TYjcJwYdZiQf2iFAzKk lsf gdrive: 2>&1 | wc -l)"
echo "NOT: hata: $(timeout 120 rclone --config $C --drive-root-folder-id 1KTwZCXwoPmq_4TYjcJwYdZiQf2iFAzKk lsf gdrive: 2>&1 >/dev/null | head -c 160)"
