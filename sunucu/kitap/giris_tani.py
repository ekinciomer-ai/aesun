#!/usr/bin/env python3
"""Giriş teşhisi (salt okunur): hesap bilgisi basmaz; yalnız durum kodları ve sitenin hata metni."""
import re, sys, urllib.error
sys.path.insert(0, "/opt/aesun/kitap")
import indir as K

def metin(b):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", b.decode("utf-8", "ignore")))

try:
    r, b = K.al("/login/")
    h = b.decode("utf-8", "ignore")
    K.not_(f"login sayfası: {r.status}, boy {len(b)}, token {'var' if K.token(h) else 'YOK'}, "
           f"cloudflare {'EVET' if 'cf-' in h.lower() and 'challenge' in h.lower() else 'hayır'}, "
           f"captcha {'EVET' if re.search('captcha|turnstile|recaptcha', h, re.I) else 'hayır'}")
    ep, sf = K.kasa("ekitapligim_eposta"), K.kasa("ekitapligim_sifre")
    K.not_(f"kasa: e-posta {len(ep)} karakter, '@' {'var' if '@' in ep else 'YOK'}, şifre {len(sf)} karakter, "
           f"baş/son boşluk {'VAR' if ep != ep.strip() or sf != sf.strip() else 'yok'}")
    r, b = K.al("/login/login", {"login": ep, "password": sf, "remember": "1", "_xfToken": K.token(h), "_xfRedirect": K.SITE + "/"})
    h2 = b.decode("utf-8", "ignore")
    K.not_(f"giriş yanıtı: {r.status}, son adres {r.geturl().replace(K.SITE,'')}, çıkış bağlantısı {'var' if '/logout/' in h2 else 'yok'}")
    K.not_("çerezler: " + ", ".join(sorted(c.name for c in K.cj)))
    r3, b3 = K.al("/account/")
    t3 = metin(b3)
    K.not_(f"/account/: son adres {r3.geturl().replace(K.SITE,'')}, oturum {'AÇIK' if 'logout' in b3.decode('utf-8','ignore') else 'kapalı'}")
    for k in ["Premium", "üyelik", "Üyelik", "süresi", "Kalan Limit"]:
        if k in t3:
            i = t3.index(k); K.not_("hesap: …" + t3[max(0,i-60):i+140].replace(ep, "***") + "…")
    r4, b4 = K.al("/books/")
    t4 = metin(b4)
    m = re.search(r"Kalan Limit: ?(\d+)", t4)
    K.not_("kitaplar sayfası limit: " + (m.group(1) if m else "görünmüyor"))
    for k in ["Premium", "üye ol", "Giriş yap"]:
        if k in t4:
            i = t4.index(k); K.not_("kitaplar: …" + t4[max(0,i-60):i+120] + "…")
    for p in [r'class="blockMessage[^"]*"[^>]*>(.*?)</div>', r'class="formRow-explain[^"]*"[^>]*>(.*?)</', r'<div class="block-body">(.*?)</div>']:
        for m in re.findall(p, h2, re.S)[:3]:
            t = metin(m.encode()).strip()
            if t and ep not in t:
                K.not_("site mesajı: " + t[:200])
    t = metin(b)
    for k in ["Yanlış şifre", "hatalı", "iki adım", "two-step", "çok fazla", "engellendi", "askıya"]:
        if k.lower() in t.lower():
            i = t.lower().index(k.lower()); K.not_("geçen ifade: …" + t[max(0, i-80):i+120].replace(ep, "***") + "…")
except urllib.error.HTTPError as e:
    K.not_(f"HTTP hata {e.code}: {e.reason}")
except Exception as e:
    K.not_(f"hata: {type(e).__name__}: {str(e)[:200]}")
