#!/bin/bash
# gonder_tamam.sh 01_sopa KOSU_NO [olcek] [ornek] : süre sınırına takılan koşunun eksik karelerini tamamlar (hazır kareler 2 gün saklanır); kare sayıları $SES/<bolum>/kareler.json'dan; tek işlik dalı push eder
set -e; B=$1; KOSU=$2; O=${3:-1.3334}; N=${4:-4}; NN=${B:0:2}; H=$(cd $(dirname $0); pwd); SES=${SES:-/home/user/v/ses}; T=$(mktemp -d)
# bekleyen koşu varken gönderme: GitHub bekleyeni iptal eder
W=$(gh api 'repos/ekinciomer-ai/aesun/actions/runs?per_page=100' --jq '[.workflow_runs[]|select((.head_branch//"")|startswith("kozmos-vucut-render-"))|select(.status=="pending")|.head_branch]|join(" ")')
[ -z "$W" ] || { echo "BEKLEYEN VAR ($W), gönderilmedi; o başlayınca yeniden dene"; exit 3; }
mkdir -p $T/bolum $T/.github/workflows; cp $H/{kit,govde,ortak,sahne,sahne2,sahne3,sahne4}.py $H/{veri,kalp}.npz $T/; cp $H/bolum/$B.py $T/bolum/; cp $H/render_tamam.yml $T/.github/workflows/kozmos_vucut.yml
jq -n --argjson r $KOSU --arg b $B --argjson k "$(cat $SES/$B/kareler.json)" --argjson o $O --argjson n $N '{bolum:$b,kare:$k,olcek:$o,ornek:$n,kosu:$r}' > $T/is.json; cat $T/is.json
cd $T; git init -q -b kozmos-vucut-render-$NN; git add -A; git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "Kozmos vücut serisi $B render"
git push -q -f https://github.com/ekinciomer-ai/aesun kozmos-vucut-render-$NN; echo gonderildi
