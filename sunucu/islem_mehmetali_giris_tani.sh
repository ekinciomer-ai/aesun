#!/bin/bash
# YALNIZ OKUMA: mehmetali neden bağlanamıyor? (IP/kişisel bilgi basılmaz, yalnız durum ve sayılar)
U=mehmetali; H=/home/$U
echo "NOT: G1 hesap: $(id $U >/dev/null 2>&1 && echo var || echo YOK) · durum: $(passwd -S $U 2>/dev/null | awk '{print $2}') · süre sonu: $(chage -l $U 2>/dev/null | awk -F': ' '/Account expires/{print $2}') · kabuk: $(getent passwd $U | cut -d: -f7)"
echo "NOT: G2 anahtar: $(grep -c 'AAAAIEYRsGSXZ3QMml29cB5vaagbPhlEZPIX358N6mYUAbXs' $H/.ssh/authorized_keys 2>/dev/null) satır · izinler: $(stat -c '%a %U' $H $H/.ssh $H/.ssh/authorized_keys 2>/dev/null | tr '\n' ' ')"
echo "NOT: G3 sshd: $(systemctl is-active ssh 2>/dev/null || systemctl is-active sshd) · port: $(sshd -T 2>/dev/null | awk '/^port /{print $2}') · AllowUsers: $(sshd -T 2>/dev/null | awk '/^allowusers/{$1="";print}' | grep -c mehmetali || true) (0 ve liste varsa engel) · liste var mı: $(sshd -T 2>/dev/null | grep -c '^allowusers')"
echo "NOT: G4 ufw 22: $(ufw status 2>/dev/null | grep -c -E '^(22|OpenSSH)')"
echo "NOT: G5 fail2ban engelli IP sayısı: $(fail2ban-client status sshd 2>/dev/null | awk -F: '/Currently banned/{print $2}' | tr -d ' ')"
L=$(journalctl -u ssh -u sshd --since '-3 days' --no-pager 2>/dev/null)
echo "NOT: G6 son 3 gün mehmetali başarılı giriş: $(echo "$L" | grep -c 'Accepted publickey for mehmetali')"
echo "NOT: G7 son 3 gün mehmetali reddedilen: $(echo "$L" | grep -c -E 'Failed .* for (invalid user )?mehmetali|Connection closed by authenticating user mehmetali|User mehmetali not allowed|Invalid user mehmetali')"
echo "NOT: G8 son ret türleri: $(echo "$L" | grep -E 'mehmetali' | grep -v Accepted | sed -E 's/.*sshd\[[0-9]+\]: //; s/[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+/IP/g; s/port [0-9]+/port N/' | sort | uniq -c | sort -rn | head -5 | tr '\n' ';' | cut -c1-500)"
echo "NOT: G9 son başarılı giriş zamanı: $(echo "$L" | grep 'Accepted publickey for mehmetali' | tail -1 | awk '{print $1,$2,$3}')"
echo "NOT: G10 farklı anahtarla deneme (Ömer'in eklediği dışında): $(echo "$L" | grep -c 'Failed publickey for mehmetali')"
echo "NOT: G11 claude: $(sudo -u $U -H bash -lc 'claude --version' 2>&1 | tail -1 | cut -c1-80)"
echo "NOT: G12 gesfin-github zamanlayıcı: $(systemctl is-active gesfin-github.timer 2>/dev/null)"
true
