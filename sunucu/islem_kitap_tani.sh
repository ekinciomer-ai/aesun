#!/bin/bash
# ekitapligim teşhisi (salt okunur, hesap bilgisi basmaz, hak harcamaz)
cp sunucu/kitap/akis_tani.py /opt/aesun/kitap/akis_tani.py
python3 /opt/aesun/kitap/akis_tani.py 2>&1 | head -60
