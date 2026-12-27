#!/usr/bin/env python3
"""Site akış teşhisi 2 (salt okunur, indirme yapmaz, hak harcamaz)."""
import re, sys, collections
sys.path.insert(0, "/opt/aesun/kitap")
import indir as K
_, b = K.al("/login/"); h = b.decode("utf-8", "ignore")
K.al("/login/login", {"login": K.kasa("ekitapligim_eposta"), "password": K.kasa("ekitapligim_sifre"), "remember": "1", "_xfToken": K.token(h), "_xfRedirect": K.SITE + "/"})
def kaliplar(h, ad):
    c = collections.Counter(re.sub(r"[0-9]+", "N", re.sub(r"/[^/]*\.\d+/", "/SLUG.N/", u)) for u in re.findall(r'(?:href|action|data-href|data-url)="(/[^"#?]*)', h))
    K.not_(ad + ": " + " | ".join(f"{k} x{v}" for k, v in c.most_common(25)))
_, b = K.al("/books/"); h = b.decode("utf-8", "ignore"); kaliplar(h, "books")
kb = re.findall(r'href="(/books/[^"#?]+/)"', h)
K.not_("ilk /books/ bağlantıları: " + ", ".join(list(dict.fromkeys(kb))[:6]))
for yol in ["/konular/savas-sanati-sun-tzu.59317/", "/konular/dunyalar-savasi-h-g-wells.37453/"]:
    try:
        r, b = K.al(yol); h = b.decode("utf-8", "ignore")
        K.not_(f"{yol} → {r.geturl().replace(K.SITE,'')}"); kaliplar(h, "kitap")
        for m in re.finditer(r"(?i)<(?:a|form|button)[^>]*(?:indir|download|ebook)[^>]*>[^<]{0,60}", h):
            K.not_("düğme: " + re.sub(r"\s+", " ", m.group(0))[:250])
        t = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h))
        for k in ["İndir", "indirme", "Kalan", "hakkınız", "limit"]:
            for mm in list(re.finditer(k, t))[:2]:
                K.not_(f"metin[{k}]: …" + t[max(0, mm.start()-70):mm.end()+90] + "…")
    except Exception as e:
        K.not_(f"{yol}: {type(e).__name__} {e}")
