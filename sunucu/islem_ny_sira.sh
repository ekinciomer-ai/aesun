#!/bin/bash
# Nasıl Yapıldı: 90 günlük planda yer bulamayan 115 videoyu sıraya alır (Ömer 01.01.2027: "Sıraya al ve yüklemeyi planla").
# 1) NY günlük sınırı 4'e, yayın saatleri 4'e çıkar (Ömer'in kanal üst sınırı 4/gün). sinirlar.json önce yedeklenir.
# 2) Listedeki kodları onaylar, planlar, yükleme kartlarını çıkarır (===YONLENDIR===; depoya Claude işler).
set -u
install -m 755 sunucu/havuz/yonetici.py /opt/aesun/havuz/yonetici.py
S=/opt/aesun/havuz/sinirlar.json
[ -f "$S" ] && cp -a "$S" "$S.yedek_$(date +%Y%m%d_%H%M%S)" && echo "NOT: sinirlar.json yedeklendi"
python3 - "$S" <<'PY'
import json, os, sys
p = sys.argv[1]
d = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
ny = d.get("NY", {}); print("NOT: NY önce:", json.dumps(ny, ensure_ascii=False))
ny["gunluk"] = max(int(ny.get("gunluk", 0) or 0), 4)
st = list(ny.get("saatler") or ["13:00", "19:30"])
for h in ["10:00", "13:00", "16:30", "19:30"]:
    if h not in st: st.append(h)
ny["saatler"] = st[:max(4, len(st))]
if ny.get("seriler"):
    for s in ["Görsel Hafıza", "Bilgi Şıklı Soru", "En İlginç Bilgiler", "Türkiye'nin En'leri", "İllere Göre Yemekler", "Türk Usulü Nasıl Yapılır?"]:
        if s not in ny["seriler"]: ny["seriler"].append(s)
d["NY"] = ny; json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("NOT: NY sonra:", json.dumps(ny, ensure_ascii=False))
PY
Y=/opt/aesun/havuz/yonetici.py
python3 $Y planla >/dev/null
n=0; for k in NY_BL_05_UNVAN NY_BL_06_SINIR NY_BL_07_KOMSU NY_BL_08_SAAT NY_BL_09_ILK NY_BL_10_BASKENT NY_BL_11_MERKEZ NY_BL_12_KITA NY_BL_13_YENI NY_BL_14_LEZZET NY_BL_15_SANAYI NY_BL_16_TREN NY_BL_17_YOL NY_BL_18_ILSAYI NY_BL_19_SEHIR NY_BL_20_TESCIL NY_BL_21_AD NY_BL_22_ESKIAD NY_BL_23_SAKIN NY_BL_24_HAYVAN NY_BL_25_KELIME NY_BL_26_PETROL NY_BL_27_YAGMUR NY_CAY_01_DEMLEME NY_EN_06_BARAJ NY_EN_07_TENHA NY_EN_08_TUNEL NY_EN_09_UCUS NY_EN_10_ILCE NY_EN_11_TURIST NY_EN_12_SAYI NY_EN_13_YOGUN NY_EN_14_YASLI NY_EN_15_GENC NY_EN_16_DOGUM NY_EN_17_IHRACAT NY_EN_18_HANE NY_EN_19_GELIR NY_EN_20_GOC NY_EN_21_EVLILIK NY_EN_22_BOSANMA NY_EN_23_TASIT NY_EN_24_PAY NY_EN_25_KONUT NY_EN_26_BUYUME NY_EN_27_LIMAN NY_HF_05_OYUN NY_HF_06_ILLER NY_HF_07_HAFIZA NY_HF_08_BAK NY_HF_09_GOZ NY_HF_10_PLAKA NY_HF_11_RENK NY_HF_12_GOZ NY_HF_13_TEST NY_HF_14_SANIYE NY_HF_15_SORU NY_HF_16_SINAV NY_HF_17_RENK NY_HF_18_DIKKAT NY_HF_19_UC NY_HF_20_GOZ NY_HF_21_ODAK NY_HF_22_BAK NY_HF_23_YAKALA NY_HF_24_SANIYE NY_HF_25_RENK NY_HF_26_HATIRLA NY_HF_27_AKIL NY_HF_28_HARITA NY_HF_29_IPUCU NY_SQ_04_SELALE NY_SQ_05_ANTIK NY_SQ_06_MAGARA NY_SQ_07_KALE NY_SQ_08_ADA NY_SQ_09_KANYON NY_SQ_10_KOPRU NY_SQ_11_CAMI NY_SQ_12_PARK NY_SQ_13_HAN NY_SQ_14_DAG NY_SQ_15_MUZE NY_SQ_16_KAYAK NY_SQ_17_PLAJ NY_SQ_18_VADI NY_SQ_19_KOY NY_SQ_20_KILISE NY_SQ_21_MEDRESE NY_SQ_22_SAAT NY_SQ_23_BURUN NY_SQ_24_TIYATRO NY_SQ_25_ILCE NY_SQ_26_HOYUK NY_SQ_27_GOLLER NY_SQ_28_CARSI NY_SQ_29_YAYLA NY_YM_06_TAT NY_YM_07_KOFTE NY_YM_08_KEBAP NY_YM_09_PEYNIR NY_YM_10_ET NY_YM_11_YORE NY_YM_12_MESHUR NY_YM_13_BAHARAT NY_YM_14_HAMUR NY_YM_15_TESCIL NY_YM_16_SAAT NY_YM_17_KAYMAK NY_YM_18_HAVUC NY_YM_19_PEYNIRLI NY_YM_20_PERDE NY_YM_21_KUMRU NY_YM_22_ELLE NY_YM_23_SALGAM NY_YM_24_SAFRAN NY_YM_25_HEYKEL ; do python3 $Y onay "$k" evet "Ömer 01.01.2027: sıraya al ve yüklemeyi planla" "" >/dev/null && n=$((n+1)); done
echo "NOT: NY onay denendi: $n kod"
python3 $Y planla >/dev/null
python3 - <<'PY'
import json, subprocess, collections
d = json.loads(subprocess.run(["python3", "/opt/aesun/havuz/yonetici.py", "durum", "--json"], capture_output=True, text=True).stdout)
L = [x for x in d["isler"] if x.get("kanal") == "Nasıl Yapıldı"]
print("NOT: NY durum:", dict(collections.Counter(x["durum"] for x in L)))
z = sorted(x["yayin_zamani"] for x in L if x["durum"] == "onaylandi" and x.get("yayin_zamani"))
print("NOT: NY onaylı zamanlı:", len(z), "ilk", z[:1], "son", z[-1:], "zamansız:", sum(1 for x in L if x["durum"] == "onaylandi" and not x.get("yayin_zamani")))
PY
python3 $Y yonlendir
