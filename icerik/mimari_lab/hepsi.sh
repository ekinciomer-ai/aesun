set -e
cd /home/claude; Q=$1; E=$Q/mimarilab_ev_sicak_1.mp3; G=$Q/mimarilab_ege_1.mp3; S=$Q/mimarilab_sehir_1.mp3; C=/home/claude/temiz_cikti; mkdir -p $C
y(){ python3 temiz.py $1 $2 $3 /tmp/$2.wav; bash sesdegis.sh $4 /tmp/$2.wav $C/$5; }
y ev avlu $E S07_Ortasi_bos_ev.mp4 S07_Ortasi_bos_ev_v2.mp4
y ev dar $E S08_Alti_metrelik_ev.mp4 S08_Alti_metrelik_ev_v2.mp4
y ev mini $E S09_Tekerlekli_ev.mp4 S09_Tekerlekli_ev_v2.mp4
y urla urla $G urla/S10_Urla_uydudan_v3.mp4 S10_Urla_uydudan_v4.mp4
y sehir zaman $S Mimari_Lab_S01_Once_bina_mi_yol_mu_v2.mp4 S01_Once_bina_mi_yol_mu_v3.mp4
y kucuk nehir $S Mimari_Lab_S02_Nehir_v2.mp4 S02_Nehir_v3.mp4
y kucuk hastane $S Mimari_Lab_S03_Hastane_v2.mp4 S03_Hastane_v3.mp4
y kucuk ciftlik $S Mimari_Lab_S04_Sut_ve_uzum_v2.mp4 S04_Sut_ve_uzum_v3.mp4
y atca atca $S Mimari_Lab_S05_Atca_v2.mp4 S05_Atca_v3.mp4
y kucuk uzun $S Mimari_Lab_Uzun_01_v3.mp4 Uzun_01_Bir_sehir_nasil_olmali_v4.mp4
y baskent bas $G baskent/S11_Baskentler.mp4 S11_Baskentler_v2.mp4
cd surus; python3 sur_temiz.py $S; bash ../sesdegis.sh ../Mimari_Lab_S06_Gece_turu_v2.mp4 ses_temiz.wav $C/S06_Gece_turu_v3.mp4; bash ../sesdegis.sh ../Mimari_Lab_S06_Gece_turu_yatay_v2.mp4 ses_temiz.wav $C/S06_Gece_turu_yatay_v3.mp4
for f in $C/*.mp4; do echo "$(basename $f) $(ffprobe -v error -show_entries stream=duration -of csv=p=0 $f|tr '\n' ' ') $(du -m $f|cut -f1)MB $(ffmpeg -hide_banner -i $f -af ebur128 -f null - 2>&1|grep 'I:'|tail -1)"; done
