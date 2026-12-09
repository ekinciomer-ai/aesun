#!/bin/bash
# Yalnız okur: disk neyle dolu (en büyük klasörler, docker, yedek, tampon).
echo "NOT: disk: $(df -h / | tail -1 | awk '{print "toplam "$2", dolu "$3", boş "$4" ("$5")"}')"
echo "NOT: kök: $(du -xsh /opt /var /home /root /tmp /usr 2>/dev/null | sort -rh | awk '{print $2" "$1}' | tr '\n' ';')"
echo "NOT: /opt: $(du -xsh /opt/* 2>/dev/null | sort -rh | head -10 | awk '{print $2" "$1}' | tr '\n' ';')"
echo "NOT: /opt/tampon: $(du -xsh /opt/tampon/* 2>/dev/null | sort -rh | head -14 | awk '{print $2" "$1}' | tr '\n' ';')"
echo "NOT: /var: $(du -xsh /var/* 2>/dev/null | sort -rh | head -6 | awk '{print $2" "$1}' | tr '\n' ';')"
echo "NOT: yedek: restic $(du -sh /var/yedek/restic 2>/dev/null | cut -f1) · dump $(du -sh /var/yedek/dump 2>/dev/null | cut -f1)"
echo "NOT: docker: $(docker system df 2>/dev/null | tail -n +2 | awk '{print $1" "$2" toplam="$4" geri_kazanılır="$5$6}' | tr '\n' ';')"
echo "NOT: docker birimleri: $(docker system df -v 2>/dev/null | sed -n '/VOLUME NAME/,/^$/p' | tail -n +2 | sort -k3 -rh | head -6 | awk '{print $1" "$3}' | tr '\n' ';')"
echo "NOT: journal $(journalctl --disk-usage 2>/dev/null | grep -o '[0-9.]*[KMG]')"
