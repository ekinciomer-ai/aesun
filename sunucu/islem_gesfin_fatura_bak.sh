#!/bin/bash
# YALNIZ OKUMA (10.12.2026): gesfin'de Ekim 2026 sonrası faturalar + sistem kullanım bedeli kalemleri; tarife_birim.json neden 9.11'de durdu.
# Müşteri adı, vergi no, ETTN, dosya bağlantısı çıktıya alınmaz.
Q(){ docker exec -i gesfin-db psql -U gesfin -d gesfin -At -F ' | ' -v ON_ERROR_STOP=1 -c "$1" 2>&1 | head -60; }
echo "NOT: son fatura tarihi / kayıt: $(Q "select max(invoice_date), count(*) from invoices where duplicate_of_invoice_id is null" | tr '\n' ' ')"
echo "NOT: aylara göre fatura sayısı (2026-08+): $(Q "select to_char(invoice_date,'YYYY-MM')||':'||count(*) from invoices where duplicate_of_invoice_id is null and invoice_date>='2026-08-01' group by 1 order by 1" | tr '\n' ' ')"
echo "== 2026-10-01 sonrası faturalar (tarih | tesis | tür | tedarikçi | ara toplam | toplam | durum)"
Q "select i.invoice_date, coalesce(f.name,i.installation_number), i.invoice_type, i.supplier_name, i.subtotal_amount, i.invoice_total, i.validation_status::text
   from invoices i left join facilities f on f.installation_number=i.installation_number
   where i.duplicate_of_invoice_id is null and i.invoice_date>='2026-10-01' order by i.invoice_date, f.name" | while IFS= read -r l; do echo "NOT: F $l"; done
echo "== sistem kullanım / üretim bedeli kalemleri (2026-09-01 sonrası: tarih | tesis | tür | kalem | miktar | birim fiyat | tutar)"
Q "select i.invoice_date, coalesce(f.name,i.installation_number), i.invoice_type, k.description, k.quantity, k.unit_price, k.subtotal
   from invoices i join invoice_items k on k.invoice_id=i.id left join facilities f on f.installation_number=i.installation_number
   where i.duplicate_of_invoice_id is null and i.invoice_date>='2026-09-01'
     and (k.description ilike '%sistem kullan%' or k.description ilike '%üretim bedeli%' or k.description ilike '%uretim bedeli%')
   order by i.invoice_date, f.name" | while IFS= read -r l; do echo "NOT: K $l"; done
echo "NOT: tarife son yazım (.tarife_son): $(t=$(cat /opt/aesun/.tarife_son 2>/dev/null); [ -n "$t" ] && date -d @$t '+%F %T' || echo yok)"
echo "NOT: isler kopyasındaki tarife_birim: $(docker exec aesun-isler sh -c 'ls -l --time-style=+%F_%T /veri/epias-ptf/n8n/tarife_birim.json; head -c 120 /veri/epias-ptf/n8n/tarife_birim.json' 2>&1 | tr '\n' ' ')"
echo "NOT: bekçi zamanlayıcısı: $(systemctl list-timers --all 2>/dev/null | grep -i bekci | tr -s ' ' | cut -c1-200)"
echo "NOT: bekçi son günlük: $(tail -2 /var/log/aesun-bekci.log 2>/dev/null | tr '\n' ' ' | cut -c1-300)"
true
