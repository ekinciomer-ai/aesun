#!/bin/bash
# Kara Kutu "Mit mi Gerçek mi?" #55-#60: Ömer'in sohbette verdiği yayın onayı (10.12.2026 18:04: "yayınla").
set -u
Y=/opt/aesun/havuz/yonetici.py
for kod in KK_MIT_55_GERI_MANEVRA KK_MIT_56_KASIS KK_MIT_57_HAYVAN_OLUSU KK_MIT_58_SERIT_DEGISTIRME KK_MIT_59_OKUL_SERVISI KK_MIT_60_AKARYAKIT; do
  python3 $Y onay "$kod" evet "Ömer sohbette onayladı 10.12.2026 18:04"
done
python3 $Y durum 2>/dev/null | grep -E "KK_MIT_(5[5-9]|60)" | sed 's/^/NOT: /' | head -12
