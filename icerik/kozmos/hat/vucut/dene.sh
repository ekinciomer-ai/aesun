#!/bin/bash
# dene.sh BOLUM CIKTI OLCEK ORNEK sahne:kare/toplam ...   (4 paralel deneme karesi)
B=$1; O=$2; S=$3; N=$4; shift 4; PY=${PY:-/home/user/v/venv/bin/python}
for a in "$@"; do s=${a%%:*}; r=${a#*:}; f=${r%/*}; n=${r#*/}; echo "$s $f $((f+1)) 1 $n"; done | SEK=1 xargs -P 4 -L 1 sh -c "$PY bolum/$B.py \$0 \$1 \$2 \$3 \$4 $S $O $N 2>&1 | grep -E '^v[0-9]|^kur|Error|error|line [0-9]+'"
