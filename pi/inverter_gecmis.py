"""AEMonitoring · inverter geçmişi ve Sungrow string analizi (n8n'siz, Pi'de).

16.12.2026: n8n aboneliği bitti. Aşağıdaki iki n8n iş akışının birebir karşılığı:
  - "AEMonitoring · İnverter geçmişi" (00:25–08:25 saatlik): Sungrow inverter günlük kWh + Inavitas inverter günlük/aylık kWh
      → epias-ptf/inverter/<sungrow|inavitas>_<yıl>.json (eksik günleri geriye doğru doldurur, son 3 günü yeniler)
  - "AEMonitoring · Sungrow string analizi (gece)" (01:40): dünkü 10 dk string akım/gerilim → inverter/sungrow_string.json
Çağrı: saha_inverter.py her 10 dk'da bir `calistir()` der; burada saat penceresi + işaretle günde/saatte bir kez çalışır.
Giriş bilgileri saha_inverter.py'nin yüklediği ~/.aesun/osos.env'den gelir; koda/çıktıya yazılmaz.
Elle: python3 pi/inverter_gecmis.py [gecmis|string] [--zorla]
"""
import json, math, os, re, sys, time
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ortak import AESUN, TR, gh, log  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "toplayicilar"))

ISARET = AESUN / "inverter_gecmis_isaret.json"
SURE_SN = 480                       # bir turda en çok ~8 dk istek (sef_pi saha_inverter'i 15 dk'da keser)


# ---------------------------------------------------------------- yardımcılar (JS ile aynı yuvarlama)
def jround(x, n=0):
    k = 10 ** n
    return math.floor(x * k + 0.5) / k


def r1(x):
    return jround(x, 1)


def r3(x):
    return None if x is None else jround(x, 3)


def sayi(v):
    try:
        f = float(v)
        return None if math.isnan(f) else f
    except (TypeError, ValueError):
        return None


def med(a):
    b = sorted(x for x in a if x is not None and not (isinstance(x, float) and math.isnan(x)))
    if not b:
        return None
    k = len(b) // 2
    return b[k] if len(b) % 2 else (b[k - 1] + b[k]) / 2


def gun_ekle(g, n):
    return (datetime.strptime(g, "%Y-%m-%d") + timedelta(days=n)).strftime("%Y-%m-%d")


def sirala(o):
    if isinstance(o, dict):
        return {k: sirala(o[k]) for k in sorted(o)}
    if isinstance(o, list):
        return [sirala(x) for x in o]
    return o


def iso_simdi():
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")


def _sg():
    import sungrow_collector as S
    return S, S.SungrowClient()


# ---------------------------------------------------------------- 1) inverter geçmişi
def _sg_kwp(p):
    tc = p.get("total_capcity") if isinstance(p.get("total_capcity"), dict) else None
    k = sayi(tc.get("value")) if tc else sayi(p.get("design_capacity"))
    if k is None:
        return None
    if tc and re.match(r"^M", str(tc.get("unit") or ""), re.I):
        k *= 1000
    elif k and k < 100:
        k *= 1000
    return k


def sungrow_gecmis(mev, dun, bitis):
    S, cli = _sg()
    var_ = set()
    for p, f in mev.items():
        if "/sungrow_" in p and f["veri"]:
            for ps, s in (f["veri"].get("santraller") or {}).items():
                for g in (s.get("gun") or {}):
                    var_.add(ps + "|" + g)
    plan, sant = [], {}
    son3 = gun_ekle(dun, -2)
    for p in cli.plants():
        ps = str(p.get("ps_id"))
        sant[ps] = {"ad": p.get("ps_name"), "kwp": _sg_kwp(p)}
        kurulum = str(p.get("install_date") or "2022-01-01")[:10]
        l = [d for d in cli.devices(ps) if int(d.get("device_type") or 0) == 1 and d.get("ps_key")]
        adlar = {d["ps_key"]: str(d.get("device_name") or d["ps_key"]) for d in l}
        keys = [d["ps_key"] for d in l]
        eksik, g = [], kurulum
        while g <= dun:
            if g >= son3 or (ps + "|" + g) not in var_:
                eksik.append(g)
            g = gun_ekle(g, 1)
        pencere, w = [], None
        for g in eksik:
            if w and (datetime.strptime(g, "%Y-%m-%d") - datetime.strptime(w["bas"], "%Y-%m-%d")).days <= 99:
                w["bit"] = g
            else:
                if w:
                    pencere.append(w)
                w = {"bas": g, "bit": g}
        if w:
            pencere.append(w)
        for pw in pencere:
            for k in range(0, len(keys), 50):
                plan.append({"ps_id": ps, "bas": pw["bas"], "bit": pw["bit"], "keys": keys[k:k + 50], "adlar": adlar})
    plan = plan[-40:]
    sg, n, bos = {}, 0, 0
    for w in plan:
        if time.time() > bitis:
            log("inverter geçmişi: süre doldu, kalan Sungrow istekleri sonraki tura")
            break
        try:
            rd = cli.call("/openapi/getDevicePointsDayMonthYearDataList", {
                "data_point": "p1", "data_type": "2", "query_type": "1",
                "start_time": w["bas"].replace("-", ""), "end_time": w["bit"].replace("-", ""),
                "order": "0", "ps_key_list": w["keys"]})
        except Exception as e:
            bos += 1
            log("Sungrow geçmiş", w["ps_id"], w["bas"], str(e)[:120])
            continue
        s = sg.setdefault(w["ps_id"], {"ad": sant[w["ps_id"]]["ad"], "kwp": sant[w["ps_id"]]["kwp"], "inv": {}, "gun": {}})
        g = w["bas"]
        while g <= w["bit"]:
            s["gun"].setdefault(g, 0)
            g = gun_ekle(g, 1)
        for key, v in (rd or {}).items():
            if not isinstance(v, dict):
                continue
            iv = s["inv"].setdefault(key, {"ad": w["adlar"].get(key, key), "gun": {}})
            for x in v.get("p1") or []:
                t = str(x.get("time_stamp"))
                val = sayi(x.get("2"))
                if val is None:
                    continue
                iv["gun"][t[:4] + "-" + t[4:6] + "-" + t[6:8]] = jround(val / 100) / 10
                n += 1
        time.sleep(2)
    for s in sg.values():
        for iv in s["inv"].values():
            for g, v in iv["gun"].items():
                if g in s["gun"]:
                    s["gun"][g] = r1(s["gun"][g] + v)
    if plan and bos == len(plan):
        raise RuntimeError("Sungrow geçmiş: tüm yanıtlar boş (%d)" % bos)
    log("Sungrow geçmiş: %d istek, %d değer, %d boş" % (len(plan), n, bos))
    return sg


def _onceki_ay(m):
    y, a = map(int, m.split("-"))
    a -= 1
    if a < 1:
        a, y = 12, y - 1
    return "%d-%02d" % (y, a)


def _sonraki_ay(m):
    y, a = map(int, m.split("-"))
    a += 1
    if a > 12:
        a, y = 1, y + 1
    return "%d-%02d" % (y, a)


def inavitas_gecmis(mev, bugun, dun, bitis):
    import inavitas as I
    from bs4 import BeautifulSoup
    cli = I.Inavitas()
    out = {}
    for p in cli.plants():
        pid = str(p["id"])
        ay, gun, ilk_ay, eski_ad = set(), set(), None, None
        for yol, f in mev.items():
            if "/inavitas_" in yol and f["veri"]:
                s = (f["veri"].get("santraller") or {}).get(pid) or {}
                eski_ad = eski_ad or s.get("ad")
                for m, v in (s.get("ay") or {}).items():
                    ay.add(m)
                    if (v or 0) > 0 and (not ilk_ay or m < ilk_ay):
                        ilk_ay = m
                gun.update((s.get("gun") or {}).keys())
        aylar, m = [], "2022-01"
        while m < bugun[:7]:
            if m not in ay:
                aylar.append(m)
            m = _sonraki_ay(m)
        # Inavitas aylık tablo verilen tarihten SONRAKİ ayı döndürüyor: m ayı için bir önceki ayın 15'i istenir
        plan = [{"tip": "M", "tarih": _onceki_ay(m) + "-15", "anahtar": m} for m in list(reversed(aylar))[:40]]
        gunler = [dun, gun_ekle(dun, -1), gun_ekle(dun, -2)]
        if ilk_ay:
            g = gun_ekle(dun, -3)
            while g >= ilk_ay + "-01" and len(gunler) < 120:
                if g not in gun:
                    gunler.append(g)
                g = gun_ekle(g, -1)
        plan += [{"tip": "D", "tarih": g, "anahtar": g} for g in gunler]
        s = {"ad": eski_ad or p.get("name"), "kwp": None, "inv": {}, "gun": {}, "ay": {}}
        gecerli = 0
        for w in plan:
            if time.time() > bitis:
                log("inverter geçmişi: süre doldu, kalan Inavitas istekleri sonraki tura")
                break
            try:
                h = cli._get("/Plants/GetPlantInverterTable", plant=pid, intervl=w["tip"], date=w["tarih"])
            except Exception as e:
                log("Inavitas geçmiş", w["tarih"], str(e)[:120])
                continue
            if 'name="Password"' in h:
                raise RuntimeError("OTURUM: Inavitas oturumu düştü")
            if "inv-table" not in h:
                continue
            gecerli += 1
            top = 0.0
            for tr in BeautifulSoup(h, "html.parser").select("tr"):
                c = [td.get_text(" ", strip=True) for td in tr.find_all("td")]
                if len(c) < 9:
                    continue
                parca = c[0].split()
                ad = parca[-1] if len(parca) > 1 else c[0]          # "<santral> INV01" → "INV01"
                kwh = I._num(c[4])
                iv = s["inv"].setdefault(ad, {"ad": ad, "kwp": I._num(c[2]), "gun": {}, "ay": {}})
                if kwh is None:
                    continue
                top += kwh
                iv["gun" if w["tip"] == "D" else "ay"][w["anahtar"]] = kwh
            s["gun" if w["tip"] == "D" else "ay"][w["anahtar"]] = r1(top)
            time.sleep(0.3)
        k = sum((x.get("kwp") or 0) for x in s["inv"].values())
        s["kwp"] = jround(k, 2) if k else None
        out[pid] = s
        log("Inavitas geçmiş %s: %d istek, %d geçerli" % (pid, len(plan), gecerli))
    return out


def gecmis_calistir():
    simdi = datetime.now(TR)
    bugun = simdi.strftime("%Y-%m-%d")
    dun = gun_ekle(bugun, -1)
    bitis = time.time() + SURE_SN
    mev = {}
    for k in ("sungrow", "inavitas"):
        for yil in range(2022, simdi.year + 1):
            yol = "inverter/%s_%d.json" % (k, yil)
            v, sha = gh(yol)
            mev[yol] = {"veri": v, "sha": sha}
    yeni = {}
    for k, f, gerek in (("sungrow", lambda: sungrow_gecmis(mev, dun, bitis), ("SUNGROW_APPKEY", "SUNGROW_SECRET", "SUNGROW_USER", "SUNGROW_PASSWORD")),
                        ("inavitas", lambda: inavitas_gecmis(mev, bugun, dun, bitis), ("INAVITAS_USER", "INAVITAS_PASS"))):
        if not all(os.environ.get(x) for x in gerek):
            log("inverter geçmişi:", k, "atlandı (giriş bilgisi yok)")
            continue
        try:
            yeni[k] = f()
        except Exception as e:
            log("inverter geçmişi", k, "HATA:", str(e)[:300])
    dosya = {}

    def al(k, yil):
        yol = "inverter/%s_%s.json" % (k, yil)
        if yol not in dosya:
            e = mev.get(yol) or {}
            v = json.loads(json.dumps(e["veri"])) if e.get("veri") else {"kaynak": k, "yil": int(yil), "santraller": {}}
            v.pop("guncellendi", None)
            eski = None
            if e.get("veri"):
                ev = dict(e["veri"])
                ev.pop("guncellendi", None)
                eski = json.dumps(sirala(ev))
            dosya[yol] = {"sha": e.get("sha"), "eski": eski, "veri": v}
        return dosya[yol]["veri"]

    for k, sant in yeni.items():
        for sid, s in (sant or {}).items():
            def S_(yil):
                v = al(k, yil)
                S = v["santraller"].setdefault(sid, {"ad": s["ad"], "kwp": s.get("kwp"), "inv": {}, "gun": {}, "ay": {}})
                S["ad"] = s["ad"]
                if s.get("kwp"):
                    S["kwp"] = s["kwp"]
                for x in ("inv", "gun", "ay"):
                    S.setdefault(x, {})
                return S
            for g, v in (s.get("gun") or {}).items():
                S_(g[:4])["gun"][g] = v
            for m, v in (s.get("ay") or {}).items():
                S_(m[:4])["ay"][m] = v
            for key, iv in (s.get("inv") or {}).items():
                def I_(yil):
                    Sx = S_(yil)
                    It = Sx["inv"].setdefault(key, {"ad": iv["ad"], "gun": {}, "ay": {}})
                    It["ad"] = iv["ad"]
                    if iv.get("kwp"):
                        It["kwp"] = iv["kwp"]
                    It.setdefault("gun", {})
                    It.setdefault("ay", {})
                    return It
                for g, v in (iv.get("gun") or {}).items():
                    I_(g[:4])["gun"][g] = v
                for m, v in (iv.get("ay") or {}).items():
                    I_(m[:4])["ay"][m] = v
    ts = iso_simdi()
    yazilan = 0
    for yol, d in dosya.items():
        if json.dumps(sirala(d["veri"])) == d["eski"]:
            continue
        v = sirala(dict(d["veri"], guncellendi=ts))
        gh(yol, v, d["sha"], "İnverter geçmişi: " + yol.split("/")[1])
        yazilan += 1
    log("inverter geçmişi: %d dosya güncellendi" % yazilan)
    return yazilan


# ---------------------------------------------------------------- 2) Sungrow string analizi
IA = ["p%d" % p for p in range(70, 86)] + ["p92", "p93"] + ["p%d" % p for p in range(313, 319)]
IV = ["p%d" % p for p in range(96, 114)]
PAR = [("060000", "085000"), ("090000", "115000"), ("120000", "145000"), ("150000", "175000"), ("180000", "195000")]


def string_hesapla(gunluk, cihaz, yanit, eski_var, hata):
    """n8n "Analiz" düğümünün birebir karşılığı. yanit: [(plan_ogesi, result_data)], gunluk yerinde güncellenir."""
    top = {}
    for w, rd in yanit:
        for key, rows in (rd or {}).items():
            if isinstance(rows, list):
                top.setdefault(w["gun"] + "|" + key, []).extend(rows)
    ok = 0
    for k, rows in top.items():
        g, key = k.split("|", 1)
        if not rows:
            continue
        ah, tepe, vs = [0.0] * len(IA), [0.0] * len(IA), [[] for _ in IV]
        kwh, n, gor = 0.0, 0, set()
        for x in rows:
            if x.get("time_stamp") in gor:
                continue
            gor.add(x.get("time_stamp"))
            pw = sayi(x.get("p24"))
            if pw is not None:
                kwh += pw / 1000 / 6
            n += 1
            for j, p in enumerate(IA):
                a = sayi(x.get(p))
                if a is not None and a > 0:
                    ah[j] += a / 6
                    if a > tepe[j]:
                        tepe[j] = a
            if pw is not None and pw > 5000:
                for j, p in enumerate(IV):
                    v = sayi(x.get(p))
                    if v is not None and v > 50:
                        vs[j].append(v)
        if not n:
            continue
        ok += 1
        gunluk.setdefault(g, {})[key] = {"kwh": r1(kwh), "ah": [r1(a) for a in ah], "tepe": [r1(t) for t in tepe],
                                         "v": [None if med(a) is None else int(jround(med(a))) for a in vs]}
    if not ok and not eski_var:
        raise RuntimeError("Sungrow 10 dk geçmiş: hiç veri gelmedi. " + " | ".join(hata[:3]))
    gunler = sorted(gunluk)[-14:]
    for g in list(gunluk):
        if g not in gunler:
            del gunluk[g]
    inv = {}
    for key, c in cihaz.items():
        gun = [(gunluk.get(g) or {}).get(key) for g in gunler]
        if not any(gun):
            continue
        inv[key] = {"ad": c["ad"], "santral": c["santral"], "model": c["model"], "ac_kwh": [x["kwh"] if x else None for x in gun], "_g": gun}
    kwh_med, ps_med = {}, {}
    for v in inv.values():
        gk = "%s|%s" % (v["santral"], v["model"])
        v["str_sayisi"] = max([0] + [len([t for t in x["tepe"] if t >= 0.5]) for x in v["_g"] if x])
        for d, k in enumerate(v["ac_kwh"]):
            if k is not None and k > 0:
                kwh_med.setdefault(gk, {}).setdefault(d, []).append(k)
                if v["str_sayisi"]:
                    ps_med.setdefault(gk, {}).setdefault(d, []).append(k / v["str_sayisi"])
    for M in (kwh_med, ps_med):
        for gk in M:
            for d in M[gk]:
                M[gk][d] = med(M[gk][d])
    for v in inv.values():
        gk = "%s|%s" % (v["santral"], v["model"])
        gm, gp = kwh_med.get(gk, {}), ps_med.get(gk, {})
        ham = [k / gm[d] if (gm.get(d) or 0) > 20 and k is not None else None for d, k in enumerate(v["ac_kwh"])]
        v["inv_oran"] = [r3(k / v["str_sayisi"] / gp[d]) if gp.get(d) and (gm.get(d) or 0) > 20 and k is not None and v["str_sayisi"]
                         else (r3(ham[d]) if ham[d] is not None else None) for d, k in enumerate(v["ac_kwh"])]
        hs = [o for o in ham if o is not None]
        os_ = [o for o in v["inv_oran"] if o is not None]
        son_h = hs[-1] if hs else None
        son = os_[-1] if os_ else None
        if son_h is None:
            v["inv_durum"] = "durdu" if all(not k for k in v["ac_kwh"]) else "bilinmiyor"
        else:
            v["inv_durum"] = "durdu" if son_h < 0.3 else ("dusuk" if son is not None and son < 0.85 else "normal")
        v["inv_oran"] = [r3(ham[d]) if ham[d] is not None and ham[d] < 0.3 else o for d, o in enumerate(v["inv_oran"])]
    grup = {}
    for v in inv.values():
        gk = "%s|%s" % (v["santral"], v["model"])
        for d, x in enumerate(v["_g"]):
            if not x or not (v["inv_oran"][d] is not None and v["inv_oran"][d] >= 0.5):
                continue
            for j, a in enumerate(x["ah"]):
                if x["tepe"][j] >= 0.5:
                    grup.setdefault(gk, {}).setdefault(d, []).append(a)
    for gk in grup:
        for d in grup[gk]:
            grup[gk][d] = med(grup[gk][d])
    oz = {"normal": 0, "zayif": 0, "dusuk": 0, "kesik": 0, "farkli": 0, "bos": 0, "inverter_durdu": 0}
    for v in inv.values():
        gm = grup.get("%s|%s" % (v["santral"], v["model"]), {})
        if v["inv_durum"] == "durdu":
            oz["inverter_durdu"] += 1
        n = 0
        for x in v["_g"]:
            if x:
                s = 0
                for j, t in enumerate(x["tepe"]):
                    if t >= 0.5:
                        s = j + 1
                n = max(n, s)
        v["stringler"] = []
        for j in range(n):
            ah = [x["ah"][j] if x else None for x in v["_g"]]
            tp = [x["tepe"][j] if x else None for x in v["_g"]]
            oran = [r3(x["ah"][j] / gm[d]) if x and gm.get(d) and v["inv_oran"][d] is not None and v["inv_oran"][d] >= 0.5 else None
                    for d, x in enumerate(v["_g"])]
            kul = any(t is not None and t >= 0.5 for t in tp)
            gec = [o for o in oran if o is not None]
            son, once = gec[-2:], gec[:-2]
            om = med(gec)
            bas = med(once) if len(once) >= 2 else None
            simdi = med(son) if son else None
            vv = med([x["v"][j] if x and j < len(x["v"]) and x["v"][j] is not None else None for x in v["_g"]])
            durum = "normal"
            if not kul:
                durum = "bos"
            elif son and all(o < 0.05 for o in son) and (bas is None or bas > 0.2):
                durum = "kesik" if (once or len(gec) > len(son)) else "bos"
            elif bas is not None and simdi is not None and simdi < 0.85 * bas:
                durum = "dusuk"
            elif bas is not None and simdi is not None and simdi < 0.93 * bas:
                durum = "zayif"
            elif om is not None and om < 0.85:
                durum = "farkli"
            oz[durum] += 1
            v["stringler"].append({"pv": j + 1, "ah": ah, "oran": oran, "oran_medyan": r3(om), "taban": r3(bas),
                                   "tepe_a": max([t for t in tp if t is not None] + [0]), "tepe_v": vv, "durum": durum})
        del v["_g"]
    return gunler, inv, oz, ok


def string_calistir(zorla=False):
    yol = "inverter/sungrow_string.json"
    bugun = datetime.now(TR).strftime("%Y-%m-%d")
    dun = gun_ekle(bugun, -1)
    eski, sha = gh(yol)
    gunluk = (eski or {}).get("gunluk") or {}
    if dun in gunluk and not zorla:
        log("string analizi: %s zaten var, atlandı" % dun)
        return 0
    gunler_c = [dun]
    for i in range(2, 15):
        if len(gunler_c) >= 2:
            break
        g = gun_ekle(bugun, -i)
        if g not in gunluk:
            gunler_c.append(g)
    S, cli = _sg()
    P = ",".join(IA + IV + ["p24"])
    cihaz, plan = {}, []
    for p in cli.plants():
        ps, ad = str(p.get("ps_id")), p.get("ps_name")
        l = [d for d in cli.devices(ps) if int(d.get("device_type") or 0) == 1 and d.get("ps_key")]
        for d in l:
            cihaz[d["ps_key"]] = {"ad": str(d.get("device_name") or d["ps_key"]), "model": d.get("device_model_code") or None,
                                  "santral": ad, "ps_id": ps}
        for g in gunler_c:
            for a, b in PAR:
                for k in range(0, len(l), 8):
                    keys = [d["ps_key"] for d in l[k:k + 8]]
                    t = g.replace("-", "")
                    plan.append({"gun": g, "ps_id": ps, "body": {"ps_key_list": keys, "points": P, "start_time_stamp": t + a,
                                                                 "end_time_stamp": t + b, "minute_interval": 10}})
    bitis = time.time() + SURE_SN
    yanit, hata = [], []
    for w in plan:
        if time.time() > bitis:
            hata.append("süre doldu")
            break
        try:
            yanit.append((w, cli.call("/openapi/getDevicePointMinuteDataList", w["body"])))
        except Exception as e:
            hata.append("%s %s %s: %s" % (w["gun"], w["ps_id"], w["body"]["start_time_stamp"][8:12], str(e)[:100]))
        time.sleep(0.6)
    gunler, inv, oz, ok = string_hesapla(gunluk, cihaz, yanit, bool(eski and eski.get("gunluk")), hata)
    veri = {"kaynak": "sungrow", "guncellendi": iso_simdi(), "gunler": gunler, "inverterler": inv, "ozet": oz,
            "gunluk": gunluk, "hata": hata[:20]}
    gh(yol, veri, sha, "Sungrow string analizi %s (%d inverter-gün)" % (gunler[-1] if gunler else dun, ok))
    log("string analizi: %d inverter-gün, %d hata" % (ok, len(hata)))
    return ok


# ---------------------------------------------------------------- zamanlama (saha_inverter.py her 10 dk çağırır)
def _isaret():
    try:
        return json.loads(ISARET.read_text())
    except Exception:
        return {}


def calistir(simdi=None):
    """00:40–08:59 arası saatte bir (xx:40 sonrası ilk tur) geçmiş; 02:10–02:39 arası günde bir string analizi.
    İkisi aynı tura düşmez (her biri en çok ~8 dk)."""
    simdi = simdi or datetime.now(TR)
    i = _isaret()
    saat = simdi.strftime("%Y-%m-%d %H")
    gun = simdi.strftime("%Y-%m-%d")
    if simdi.hour == 2 and 10 <= simdi.minute < 40 and i.get("string") != gun and \
            all(os.environ.get(x) for x in ("SUNGROW_APPKEY", "SUNGROW_SECRET", "SUNGROW_USER", "SUNGROW_PASSWORD")):
        i["string"] = gun
        ISARET.write_text(json.dumps(i))
        try:
            string_calistir()
        except Exception as e:
            log("string analizi HATA:", str(e)[:300])
    if simdi.hour <= 8 and simdi.minute >= 40 and i.get("gecmis") != saat:
        i["gecmis"] = saat
        ISARET.write_text(json.dumps(i))
        try:
            gecmis_calistir()
        except Exception as e:
            log("inverter geçmişi HATA:", str(e)[:300])


if __name__ == "__main__":
    import saha_inverter  # noqa: F401  (osos.env'i yükler)
    a = sys.argv[1:]
    if "gecmis" in a:
        gecmis_calistir()
    elif "string" in a:
        string_calistir(zorla="--zorla" in a)
    else:
        calistir()
