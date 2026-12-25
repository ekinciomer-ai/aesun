#!/bin/bash
# Ömer onayı (26.12.2026): fail2ban'de engelli IP, mehmetali'nin son 30 günde başarıyla girdiği bir IP ise engel kaldırılır;
# bu IP'ler sshd muaf listesine eklenir. Başka IP'ye dokunulmaz. IP basılmaz.
IPS=$(journalctl -u ssh -u sshd --since '-30 days' --no-pager 2>/dev/null | grep 'Accepted publickey for mehmetali' | grep -oE 'from [0-9.]+' | awk '{print $2}' | sort -u)
BAN=$(fail2ban-client status sshd 2>/dev/null | awk -F'list:' '/Banned IP list/{print $2}')
E=0
for ip in $BAN; do echo "$IPS" | grep -qx "$ip" && { fail2ban-client set sshd unbanip $ip >/dev/null 2>&1; E=$((E+1)); }; done
if [ -n "$IPS" ]; then
  for ip in $IPS; do fail2ban-client set sshd addignoreip $ip >/dev/null 2>&1; done
  mkdir -p /etc/fail2ban/jail.d
  { echo "[sshd]"; echo "ignoreip = 127.0.0.1/8 ::1 $(echo $IPS | tr '\n' ' ')"; } > /etc/fail2ban/jail.d/60-mehmetali.local
  chmod 600 /etc/fail2ban/jail.d/60-mehmetali.local
fi
fail2ban-client -t >/dev/null 2>&1 && G=geçerli || { rm -f /etc/fail2ban/jail.d/60-mehmetali.local; G="HATA-geri alındı"; }
echo "NOT: F1 Mehmet Ali'nin bilinen adres sayısı: $(echo "$IPS" | grep -c .) · engeli kaldırılan: $E · kalan engelli: $(fail2ban-client status sshd 2>/dev/null | awk -F: '/Currently banned/{print $2}' | tr -d ' \t') · ayar: $G"
