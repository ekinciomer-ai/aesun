#!/bin/bash
# yayina.sh DAL_NN AD [AD...] : ör. yayina.sh 0304 VUCUT_03_KURSUN VUCUT_04_KEMIK
# rc içindeki TR/EN videoları 95 MB parçalarla kozmos-vucut-yayin-NN dalına koyar, sunucuya aktarma koşusunu başlatır.
# Koşu başarıyla bitince: kart.py NN, commit, push.
set -e
N=$1; shift; R=$(git -C $(dirname $0) rev-parse --show-toplevel); RC=${RC:-/home/user/v/rc}; D=kozmos-vucut-yayin-$N; W=$(mktemp -d /home/user/yayin.XXXX); mkdir $W/tam; cd $W; git init -q; PL=
for f in "$@"; do for l in TR EN; do [ $l = TR ] && K=KZ_ || K=KZEN_; n=$K$f.mp4; ln -s $RC/${f}_$l.mp4 $n; split -b 95m -d $n tam/$n.parca; sha256sum $n >> tam/sha256.txt; rm $n; PL="$PL $D:$K$f"; done; done
git config user.name "$(git -C $R config user.name)"; git config user.email "$(git -C $R config user.email)"; git config core.compression 0; git config pack.window 0
git remote add origin "$(git -C $R remote get-url origin)"; git checkout -q -b $D; git add tam; git commit -qm "Vücut $N yayın dosyaları" ${IMZA:+-m "$IMZA"}; git push -q -u origin $D
gh api -X POST repos/ekinciomer-ai/aesun/actions/workflows/orman_video.yml/dispatches -f ref=main -f 'inputs[adim]=sunucuya' -f "inputs[dal]=vucut-yayin-$N" -f "inputs[planlar]=${PL# }"
cd /; rm -rf $W; echo "gönderildi:$PL"
