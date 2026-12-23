#!/bin/bash
# Tampon bölge: notebooklm-py 0.8.7 (MIT, github.com/teng-lin/notebooklm-py) — Gemini Notebook (NotebookLM) komut aracı.
# Yalnız /opt/tampon/notebooklm içine, ayrı venv. Port açmaz, servis/zamanlayıcı kurmaz, Google girişi yapmaz.
# Geri alma: rm -rf /opt/tampon/notebooklm
set -uo pipefail
D=/opt/tampon/notebooklm; SURUM=0.8.7
OZET=893ebad9087cab926a184c9300a33703f4b8114397b48a7588ca10d677fae8f0
mkdir -p $D/ev $D/paket; chmod 700 $D $D/ev
[ -x $D/venv/bin/pip ] || { python3 -m venv $D/venv || { echo "NOT: HATA venv kurulamadı"; exit 1; }; }
$D/venv/bin/pip -q download --no-deps -d $D/paket notebooklm-py==$SURUM || { echo "NOT: HATA paket inmedi"; exit 1; }
W=$D/paket/notebooklm_py-$SURUM-py3-none-any.whl
echo "$OZET  $W" | sha256sum -c --quiet || { echo "NOT: HATA paket özeti tutmuyor, kurulmadı"; exit 1; }
$D/venv/bin/pip -q install "$W[headless]" >$D/pip.log 2>&1 || { tail -5 $D/pip.log; echo "NOT: HATA kurulum başarısız"; exit 1; }
cat > $D/nlm <<'S'
#!/bin/bash
umask 077; export NOTEBOOKLM_HOME=/opt/tampon/notebooklm/ev
exec /opt/tampon/notebooklm/venv/bin/notebooklm "$@"
S
chmod 700 $D/nlm
V=$($D/nlm --version 2>&1) || { echo "NOT: HATA araç açılmadı"; exit 1; }
echo "NOT: kuruldu: $V"
K=$(curl -s -o /dev/null -m 20 -w '%{http_code}' https://notebooklm.google.com/); echo "NOT: sunucudan Google servisine erişim kodu: $K"
echo "NOT: yer $(du -sh $D | cut -f1)"
