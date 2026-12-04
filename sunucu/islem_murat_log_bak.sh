#!/bin/bash
# salt okunur: Murat denemesi kayıtları
grep '^NOT:' /opt/tampon/insan/murat.log | tr -d "'" | cut -c1-260 | head -40
grep -iE 'error|exception' /opt/tampon/insan/murat.log | grep -v '^NOT' | tr -d "'" | head -8 | cut -c1-200 | sed 's/^/NOT: log /'
