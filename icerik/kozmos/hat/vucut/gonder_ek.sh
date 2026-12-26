#!/bin/bash
# gonder_ek.sh AD 01_sopa:v8:240 02_gunes:v9:230 ... : tek tek sahneleri (birkaç bölümden) tek koşuda render eder; çıktı kozmos-vucut-cikti-ek-AD
set -e; AD=$1; shift; H=$(cd $(dirname $0); pwd); T=$(mktemp -d)
# bekleyen koşu varken gönderme: GitHub bekleyeni iptal eder
W=$(gh api 'repos/ekinciomer-ai/aesun/actions/runs?per_page=100' --jq '[.workflow_runs[]|select((.head_branch//"")|startswith("kozmos-vucut-render-"))|select(.status!="in_progress" and .status!="completed")|.head_branch]|join(" ")')
[ -z "$W" ] || { echo "BEKLEYEN VAR ($W), gönderilmedi; o başlayınca yeniden dene"; exit 3; }
mkdir -p $T/bolum $T/.github/workflows; cp $H/{kit,govde,sahne,sahne2,sahne3,sahne4}.py $H/{veri,kalp}.npz $T/; for q in "$@"; do cp $H/bolum/${q%%:*}.py $T/bolum/; done; cp $H/render_ek.yml $T/.github/workflows/kozmos_vucut.yml
jq -n --arg a $AD --argjson o ${OLCEK:-1.3334} --argjson n ${ORNEK:-4} '{ad:$a,isler:$ARGS.positional,olcek:$o,ornek:$n}' --args "$@" > $T/is.json; cat $T/is.json
cd $T; git init -q -b kozmos-vucut-render-ek-$AD; git add -A; git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "Kozmos vücut serisi ek sahneler $AD"
git push -q -f https://github.com/ekinciomer-ai/aesun kozmos-vucut-render-ek-$AD; echo gonderildi
