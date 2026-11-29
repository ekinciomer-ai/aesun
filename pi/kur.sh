#!/usr/bin/env bash
# AEMonitoring — Raspberry Pi kurulumu (tek komut):
#   curl -fsSL https://raw.githubusercontent.com/ekinciomer-ai/aesun/main/pi/kur.sh | bash
# sudo şifresi varsa systemd, yoksa kullanıcı crontab'ı ile kurar (şifre gerekmez).
set -uo pipefail
KULLANICI="$(id -un)"; EV="$HOME"; KOK="$EV/aesun"
echo "== AEMonitoring Pi kurulumu ($KULLANICI, $KOK)"
SUDO=0; sudo -n true 2>/dev/null && SUDO=1
[ "$SUDO" = 1 ] && echo "sudo: var (systemd ile kurulacak)" || echo "sudo: şifresiz yetki yok, crontab ile kurulacak (şifre gerekmez)"

# Kod
if command -v git >/dev/null; then
  if [ -d "$KOK/.git" ]; then git -C "$KOK" pull -q; else git clone -q https://github.com/ekinciomer-ai/aesun "$KOK"; fi
else
  mkdir -p "$KOK" && curl -fsSL https://github.com/ekinciomer-ai/aesun/archive/refs/heads/main.tar.gz | tar xz -C "$KOK" --strip-components=1
fi
# Python ve requests
PY=python3
if ! $PY -c "import requests" 2>/dev/null; then
  if [ -x "$EV/SAHA/venv/bin/python" ] && "$EV/SAHA/venv/bin/python" -c "import requests" 2>/dev/null; then PY="$EV/SAHA/venv/bin/python"
  elif [ "$SUDO" = 1 ]; then sudo apt-get install -y -qq python3-requests >/dev/null
  else $PY -m pip install --user -q --break-system-packages requests || $PY -m pip install --user -q requests; fi
fi
echo "python: $PY"

# OSOS ayarları
mkdir -p "$EV/.aesun"; ENV="$EV/.aesun/osos.env"
if [ ! -s "$ENV" ]; then
  echo "-- OSOS ayarları (yazdıklarınız ekranda görünmez)"
  read -rp  "OSOS kullanıcı adı: " U </dev/tty
  read -rsp "OSOS şifresi: " S </dev/tty; echo
  read -rsp "GitHub token (epias-ptf, Contents: Read and write): " G </dev/tty; echo
  printf 'OSOS_KULLANICI=%s\nOSOS_SIFRE=%s\nGITHUB_TOKEN=%s\n' "$U" "$S" "$G" > "$ENV"
  chmod 600 "$ENV"
fi
G="$(grep '^GITHUB_TOKEN=' "$ENV" | cut -d= -f2-)"
NABIZ=1; [ -z "$G" ] && NABIZ=0 && echo "GitHub token boş: nabız kurulmuyor."
chmod +x "$KOK/pi/nabiz.sh"

if [ "$SUDO" = 1 ]; then
  for b in aesun-osos.service aesun-osos.timer aesun-nabiz.service aesun-nabiz.timer; do
    sed -e "s#/home/pi/aesun#$KOK#g" -e "s#^User=pi#User=$KULLANICI#" -e "s#/usr/bin/python3#$PY#" "$KOK/pi/$b" | sudo tee "/etc/systemd/system/$b" >/dev/null
  done
  grep -q '^User=' /etc/systemd/system/aesun-nabiz.service || sudo sed -i "/^\[Service\]/a User=$KULLANICI" /etc/systemd/system/aesun-nabiz.service
  sudo systemctl daemon-reload && sudo systemctl enable --now aesun-osos.timer aesun-nabiz.timer
else
  ( crontab -l 2>/dev/null | grep -v -e 'osos_toplayici.py' -e 'pi/nabiz.sh' -e 'pi/cihaz_yonetimi.py' -e 'pi/cihaz_ogrenme.py' -e 'pi/ag_tara.py' -e 'aesun pull' -e 'pi/cihaz_detay.py' -e 'pi/canli.py' -e 'pi/yedek.py' ;
    echo "10 * * * * $PY $KOK/toplayicilar/osos_toplayici.py >> $KOK/osos.log 2>&1";
    [ "$NABIZ" = 1 ] && echo "*/10 * * * * $KOK/pi/nabiz.sh >> $KOK/nabiz.log 2>&1"
    [ "$NABIZ" = 1 ] && echo "*/5 * * * * flock -w 90 /tmp/aesun_cy.lock python3 $KOK/pi/cihaz_yonetimi.py >> $KOK/cihaz_yonetimi.log 2>&1"
    [ "$NABIZ" = 1 ] && echo "* * * * * flock -n /tmp/aesun_cy.lock python3 $KOK/pi/cihaz_yonetimi.py --tetik >> $KOK/cihaz_yonetimi.log 2>&1"
    [ "$NABIZ" = 1 ] && echo "* * * * * flock -n /tmp/aesun_og.lock python3 $KOK/pi/cihaz_ogrenme.py >> $KOK/cihaz_ogrenme.log 2>&1"
    echo "*/30 * * * * cd $KOK && { git pull -q --ff-only || { git fetch -q origin main && git branch -f yedek-oto HEAD && git reset -q --hard origin/main && echo \"\$(date) onarildi: yerel ayrisma yedek-oto dalina alindi\"; }; } >> $KOK/guncelle.log 2>&1 # aesun pull"
    [ "$NABIZ" = 1 ] && echo "3,18,33,48 * * * * flock -n /tmp/aesun_ag.lock python3 $KOK/pi/ag_tara.py >> $KOK/ag_tara.log 2>&1"
    VPY="$EV/SAHA/antminer/venv/bin/python"; [ -x "$VPY" ] || VPY=python3
    [ "$NABIZ" = 1 ] && echo "2-59/5 * * * * flock -n /tmp/aesun_detay.lock $VPY $KOK/pi/cihaz_detay.py >> $KOK/cihaz_detay.log 2>&1"
    [ "$NABIZ" = 1 ] && echo "* * * * * flock -n /tmp/aesun_canli.lock $VPY $KOK/pi/canli.py >> $KOK/canli.log 2>&1"
    echo "30 3 * * * python3 $KOK/pi/yedek.py >> $KOK/yedek.log 2>&1" ) | crontab -
  echo "crontab:"; crontab -l | grep aesun/
fi

echo "-- İlk OSOS denemesi (son 2 gün)"
$PY "$KOK/toplayicilar/osos_toplayici.py" --gun 2
if [ "$NABIZ" = 1 ]; then echo "-- Nabız"; "$KOK/pi/nabiz.sh" && cat "$KOK/onbellek/kaynak.txt"; fi
echo "== Bitti. Kayıt: $KOK/osos.log  |  Güncelleme: bu komutu tekrar çalıştırın."
