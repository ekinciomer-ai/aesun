cd /home/claude/baskent; npx esbuild baskent.js --bundle --minify --format=iife --outfile=baskent.bundle.js --log-level=warning; python3 bolumler.py || exit 1; rm -f k_*
AD=bas OL=.5 SS=1.5 SM=4096 python3 film.py kare "$@" 2>&1 | grep -v "GL D"; python3 /tmp/mon.py
