cd /home/claude/urla; npx esbuild urla.js --bundle --minify --format=iife --outfile=urla.bundle.js --log-level=warning; python3 bolum.py || exit 1; rm -f k_*
AD=urla OL=.5 SS=1.5 SM=4096 python3 film.py kare "$@" 2>&1 | grep -v "GL D"
sed -n '/^import glob/,/^P$/p' /home/claude/ev/bak.sh | sed '$d' > /tmp/mon.py; python3 /tmp/mon.py
