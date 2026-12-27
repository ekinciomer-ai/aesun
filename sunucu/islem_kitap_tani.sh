#!/bin/bash
# ekitapligim giriş teşhisi (salt okunur, hesap bilgisi basmaz)
cp sunucu/kitap/giris_tani.py /opt/aesun/kitap/giris_tani.py
python3 /opt/aesun/kitap/giris_tani.py
grep -h 'NOT:' /var/log/aesun-kitap.log 2>/dev/null | grep -v 'giriş yapılamadı' | tail -n 8
