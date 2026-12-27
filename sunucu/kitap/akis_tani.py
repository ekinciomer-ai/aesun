#!/usr/bin/env python3
"""Site akış teşhisi (salt okunur, indirme yapmaz, hak harcamaz)."""
import re, sys
sys.path.insert(0, "/opt/aesun/kitap")
import indir as K
_, b = K.al("/login/"); h = b.decode("utf-8", "ignore")
K.al("/login/login", {"login": K.kasa("ekitapligim_eposta"), "password": K.kasa("ekitapligim_sifre"), "remember": "1", "_xfToken": K.token(h), "_xfRedirect": K.SITE + "/"})
K.not_("xf_user çerezi: " + ("var" if any(c.name == "xf_user" for c in K.cj) else "YOK"))
_, b = K.al("/books/"); h = b.decode("utf-8", "ignore")
for m in re.finditer(r"(?i)limit|hak[kı]|kalan|data-[a-z-]*(?:limit|quota|remaining)[a-z-]*=\"[^\"]*\"|/api/[a-z0-9/_-]+|fetch\(['\"][^'\"]+", h):
    s = h[max(0, m.start()-90):m.end()+90].replace("\n", " ")
    if "omere" not in s: K.not_("books: …" + re.sub(r"\s+", " ", s) + "…")
links = re.findall(r'href="(/konular/[^"]+/)"', h)
K.not_(f"books kitap bağlantısı: {len(set(links))}")
if links:
    _, b = K.al(links[0]); h = b.decode("utf-8", "ignore")
    K.not_("kitap sayfası: " + links[0])
    for m in re.finditer(r"(?i)download-ebook[^\"' ]*|<form[^>]*download[^>]*>|kalan[^<]{0,60}|limit[^<]{0,60}", h):
        K.not_("kitap: …" + re.sub(r"\s+", " ", h[max(0, m.start()-60):m.end()+60]) + "…")
