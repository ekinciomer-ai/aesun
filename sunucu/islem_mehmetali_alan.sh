#!/bin/bash
# Ek kullanıcıya (mehmetali) kendi çalışma alanı (Ömer isteği 10.12.2026):
# - ~/alan/dosyalar : dosya yükleme/indirme (SFTP: FileZilla/WinSCP, mevcut anahtarıyla)
# - alan-kutu       : yalnız ona ait yalıtılmış kutu (konteyner). İçinde yönetici; apt/pip/npm ile istediğini kurar.
#                     Kurulanlar kalıcıdır. Kaynak sınırlı (2 GB bellek, 1,5 çekirdek), diğer uygulamalara/veritabanlarına/
#                     docker'a erişimi yok, dışarıya port açmaz. ~/alan kutunun içinde /alan olarak görünür.
# - Ana hesap kısıtlamaları aynen kalır (root/sudo/docker yok; /opt ve yedekler kapalı).
set -u
U=mehmetali; H=/home/$U
KEY='ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIEYRsGSXZ3QMml29cB5vaagbPhlEZPIX358N6mYUAbXs mehmetali'
id $U >/dev/null 2>&1 || { echo "NOT: HATA hesap yok — önce gesfin_hesap_kur çalıştırılmalı"; exit 1; }

# Hesap kapalıysa aç (yalnız anahtarla giriş)
usermod -U -e "" $U 2>/dev/null; passwd -l $U >/dev/null 2>&1
install -d -m 700 -o $U -g $U $H/.ssh
grep -qF "$KEY" $H/.ssh/authorized_keys 2>/dev/null || { printf '%s\n' "$KEY" > $H/.ssh/authorized_keys; chown $U:$U $H/.ssh/authorized_keys; chmod 600 $H/.ssh/authorized_keys; }

# Alan klasörleri
install -d -m 750 -o $U -g $U $H/alan $H/alan/dosyalar $H/alan/kurulum

# Ağ: yalnız bu kutuya ait ayrı ağ (diğer konteyner ağlarına bağlı değil)
docker network inspect mehmetali-ag >/dev/null 2>&1 || docker network create --driver bridge mehmetali-ag >/dev/null
docker image inspect ubuntu:24.04 >/dev/null 2>&1 || docker pull -q ubuntu:24.04 >/dev/null

cat > /usr/local/bin/alan-kutu <<'K'
#!/bin/bash
# mehmetali'nin yalıtılmış kurulum kutusu. Kullanım: alan-kutu  (aç/gir) | alan-kutu durdur | alan-kutu sifirla
[ "$(id -u)" = 0 ] || exec sudo -n /usr/local/bin/alan-kutu "$@"
N=mehmetali-kutu; H=/home/mehmetali
case "${1:-}" in
  durdur) docker stop -t 5 $N >/dev/null 2>&1; echo "Kutu durduruldu (kurulumlar duruyor)."; exit 0;;
  sifirla) docker rm -f $N >/dev/null 2>&1; echo "Kutu sıfırlandı. ~/alan içindeki dosyaların duruyor."; exit 0;;
  "") ;;
  *) echo "Kullanım: alan-kutu | alan-kutu durdur | alan-kutu sifirla"; exit 1;;
esac
if ! docker inspect $N >/dev/null 2>&1; then
  docker run -d --name $N --hostname alan --network mehmetali-ag \
    --memory 2g --memory-swap 2g --cpus 1.5 --pids-limit 512 \
    --cap-drop ALL --cap-add CHOWN --cap-add DAC_OVERRIDE --cap-add FOWNER --cap-add SETUID --cap-add SETGID --cap-add KILL --cap-add FSETID \
    --security-opt no-new-privileges --restart no \
    -v $H/alan:/alan -w /alan --label aesun.sahip=mehmetali \
    ubuntu:24.04 sleep infinity >/dev/null || { echo "Kutu açılamadı."; exit 1; }
fi
docker start $N >/dev/null 2>&1
echo "Kutudasın. Çıkmak için: exit   (dosyaların: /alan)"
docker exec -it -w /alan -e TERM=xterm-256color $N bash
# kutuda oluşan dosyalar SFTP'den de düzenlenebilsin
chown -R mehmetali:mehmetali $H/alan 2>/dev/null
K
chmod 755 /usr/local/bin/alan-kutu

# Yetki: mevcut gesfin komutlarına alan-kutu eklenir
cat > /etc/sudoers.d/60-mehmetali <<'D'
mehmetali ALL=(root) NOPASSWD: /usr/local/bin/gesfin-yenile "", /usr/local/bin/gesfin-gunluk "", /usr/local/bin/gesfin-kopya-tazele "", /usr/local/bin/alan-kutu, /usr/local/bin/alan-kutu *
D
chmod 440 /etc/sudoers.d/60-mehmetali
visudo -cf /etc/sudoers.d/60-mehmetali >/dev/null || { echo "NOT: HATA sudoers geçersiz, kaldırıldı"; rm -f /etc/sudoers.d/60-mehmetali; exit 1; }

# Kılavuz
grep -q 'ÇALIŞMA ALANI' $H/BENI-OKU.txt 2>/dev/null || cat >> $H/BENI-OKU.txt <<'B'

ÇALIŞMA ALANI (yeni)
- ~/alan/dosyalar  : dosya ekleme/alma. FileZilla veya WinSCP ile SFTP: sunucu adresi, kullanıcı mehmetali, mevcut anahtarınız.
- ~/alan/kurulum   : kurulum dosyalarınız için
- alan-kutu        : size ait ayrı kutuya girer. İçinde yöneticisiniz: apt install / pip install / npm install serbest.
                     Kurduklarınız kalıcıdır. ~/alan kutunun içinde /alan klasörüdür.
- alan-kutu durdur : kutuyu durdurur      - alan-kutu sifirla : kutuyu sıfırlar (~/alan'daki dosyalar silinmez)
Not: Kutu sunucudaki diğer uygulamalara ve veritabanlarına erişemez; dışarıya port açılmaz. Yayına alınacak bir şey
için Ömer Bey'e iletin.
B
chown $U:$U $H/BENI-OKU.txt

# Doğrulama (yalnız sayılar/durum)
docker rm -f mehmetali-kutu >/dev/null 2>&1
sudo -u $U -H sudo -n /usr/local/bin/alan-kutu durdur >/dev/null 2>&1
T=$(docker run --rm --network mehmetali-ag --cap-drop ALL --cap-add CHOWN --cap-add DAC_OVERRIDE --cap-add FOWNER --cap-add SETUID --cap-add SETGID --cap-add FSETID --security-opt no-new-privileges -v $H/alan:/alan ubuntu:24.04 bash -c 'touch /alan/.deneme && rm /alan/.deneme && apt-get update -qq >/dev/null 2>&1 && echo kurulum-ok' 2>&1 | tail -1)
echo "NOT: M1 hesap: $(passwd -S $U | awk '{print $2}') (L=şifreyle giriş kapalı, anahtarla açık) · süre sonu: $(chage -l $U | awk -F': ' '/Account expires/{print $2}')"
echo "NOT: M2 alan klasörleri: $(ls $H/alan | tr '\n' ' ') · sahibi: $(stat -c %U $H/alan)"
echo "NOT: M3 kutu deneme (dosya yazma + paket listesi indirme): ${T}"
echo "NOT: M4 yetkiler: $(sudo -l -U $U | grep -oE '/usr/local/bin/[a-z-]+' | sort -u | tr '\n' ' ')"
echo "NOT: M5 kısıtlar: /opt $(sudo -u $U ls /opt >/dev/null 2>&1 && echo AÇIK-HATA || echo kapalı) · docker $(sudo -u $U docker ps >/dev/null 2>&1 && echo AÇIK-HATA || echo kapalı)"
exit 0
