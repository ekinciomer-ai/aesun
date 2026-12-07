#!/bin/bash
# A3 faturası tanı 2 — YALNIZ OKUMA. 2026-09 sonrası A3 faturaları: tarih, tür, eklenme, kopya, kalem adları. Tutar/kimlik yazmaz.
Q(){ docker exec -i gesfin-db psql -U gesfin -d gesfin -At -v ON_ERROR_STOP=1 -c "$1" 2>&1 | tr '\n' ';' | cut -c1-1800; }
T=$(docker exec aesun-isler cat /veri/epias-ptf/ozel/tesis.json 2>/dev/null | python3 -c "import json,sys;print(json.load(sys.stdin)['tesisat']['A3'])" 2>/dev/null)
[ -n "$T" ] || { echo "NOT: HATA A3 tesisat no okunamadı"; exit 0; }
W="ltrim(i.installation_number,'0')=ltrim('$T','0') and i.invoice_date >= '2026-08-15'"
echo "NOT: A3 2026-09+ (id|tarih|tür|tedarikçi|eklenme|kopya_of|çıkarım|doğrulama|klasör): $(Q "select i.id||'|'||i.invoice_date||'|'||i.invoice_type||'|'||split_part(coalesce(i.supplier_name,'-'),' ',1)||'|'||to_char(i.created_at at time zone 'Europe/Istanbul','MM-DD HH24:MI')||'|'||coalesce(i.duplicate_of_invoice_id::text,'-')||'|'||coalesce(i.extraction_status::text,'-')||'|'||coalesce(i.validation_status::text,'-')||'|'||coalesce(i.drive_folder_path,'-') from invoices i where $W order by i.invoice_date, i.id")"
echo "NOT: A3 2026-09+ kalemler (id: ad/birim/miktar var mı): $(Q "select i.id||': '||string_agg(k.description||'/'||coalesce(k.unit,'-')||'/'||(k.quantity is not null)::text, ', ' order by k.id) from invoices i join invoice_items k on k.invoice_id=i.id where $W group by i.id order by i.id")"
echo "NOT: tesisat no biçimleri (A3): $(Q "select distinct length(installation_number)||'h' from invoices i where $W")"
echo "NOT: son Drive senkronları: $(Q "select string_agg(x, ' ; ') from (select id||' '||to_char(started_at at time zone 'Europe/Istanbul','MM-DD HH24:MI')||' '||coalesce(status::text,'-') x from drive_sync_runs order by id desc limit 5) a" 2>&1)"
true
