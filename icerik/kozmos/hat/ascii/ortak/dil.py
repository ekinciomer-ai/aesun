"""Dil desteği: DIL=en ortam değişkeni + <seri>/ceviri_en.json sözlüğü (TR → EN). Eksik metin DIL_EKSIK dosyasına yazılır."""
import os, json, atexit
DIL = os.environ.get('DIL', 'tr')
_S, _E = {}, set()
def yukle(yol):
    if DIL != 'tr' and os.path.exists(yol): _S.update(json.load(open(yol, encoding='utf-8')))
def t(s):
    if DIL == 'tr' or not s: return s
    if s in _S: return _S[s]
    _E.add(s); return s
@atexit.register
def _yaz():
    if _E and os.environ.get('DIL_EKSIK'): json.dump(sorted(_E), open(os.environ['DIL_EKSIK'], 'w'), ensure_ascii=False, indent=1)
