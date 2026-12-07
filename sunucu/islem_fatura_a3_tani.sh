#!/bin/bash
# A3 (Aksaray 3) faturası tanı — YALNIZ OKUMA. Tesisat no depoda yok: sunucudaki gizli tesis dosyasından okunur.
# Çıktıda tutar, tesisat no, müşteri adı, ETTN yok; yalnız tarih, tür, kalem adları ve sayılar.
Q(){ docker exec -i gesfin-db psql -U gesfin -d gesfin -At -v ON_ERROR_STOP=1 -c "$1" 2>&1 | tr '\n' '¦' | cut -c1-1500; }
T=$(docker exec aesun-isler cat /veri/epias-ptf/ozel/tesis.json 2>/dev/null | python3 -c "import json,sys;print(json.load(sys.stdin)['tesisat']['A3'])" 2>/dev/null)
[ -n "$T" ] || { echo "NOT: HATA A3 tesisat no okunamadı"; exit 0; }
echo "NOT: invoices sütunları: $(Q "select string_agg(column_name,',' order by ordinal_position) from information_schema.columns where table_name='invoices'")"
echo "NOT: facilities sütunları: $(Q "select string_agg(column_name,',' order by ordinal_position) from information_schema.columns where table_name='facilities'")"
echo "NOT: A3 tesis kaydı var mı: $(Q "select count(*) from facilities where ltrim(installation_number,'0')=ltrim('$T','0')")"
echo "NOT: A3 faturaları (tarih|tür|tedarikçi ilk kelime|durum|inceleme|kalem sayısı|kopya mı): $(Q "select i.id||'|'||coalesce(i.invoice_date::text,'-')||'|'||coalesce(i.invoice_type::text,'-')||'|'||coalesce(split_part(i.supplier_name,' ',1),'-')||'|'||coalesce(i.validation_status::text,'-')||'|'||coalesce(i.needs_manual_review::text,'-')||'|'||(select count(*) from invoice_items k where k.invoice_id=i.id)||'|'||(i.duplicate_of_invoice_id is not null) from invoices i where ltrim(i.installation_number,'0')=ltrim('$T','0') order by i.invoice_date")"
echo "NOT: son 60 günde gelen faturalar (tesisat sonu 2 hane|tarih|tür): $(Q "select right(i.installation_number,2)||'|'||coalesce(i.invoice_date::text,'-')||'|'||coalesce(i.invoice_type::text,'-') from invoices i where i.created_at > now() - interval '60 days' order by i.created_at desc limit 40" )"
echo "NOT: son A3 faturasının kalemleri (ad|birim|miktar var mı): $(Q "select k.description||'|'||coalesce(k.unit,'-')||'|'||(k.quantity is not null) from invoice_items k where k.invoice_id=(select id from invoices where ltrim(installation_number,'0')=ltrim('$T','0') and duplicate_of_invoice_id is null order by invoice_date desc limit 1) order by k.id")"
echo "NOT: tüm fatura sayısı / son eklenme: $(Q "select count(*)||' / '||max(created_at)::text from invoices")"
B=gesfin-backend
echo "NOT: içeri alma kodu (drive/imap/mail/zamanlayıcı): $(docker exec $B sh -c 'grep -r -l -i -E "imap|gmail|drive|scheduler|apscheduler|cron|celery|poll" /app --include=*.py 2>/dev/null | head -15' | tr '\n' ' ' | cut -c1-600)"
echo "NOT: zamanlanmış işler: $(docker exec $B sh -c 'grep -r -h -o -i -E "(add_job|cron|interval|schedule)[^\n]{0,90}" /app --include=*.py 2>/dev/null | head -10' | tr '\n' '¦' | cut -c1-900)"
echo "NOT: kapsayıcılar: $(docker ps --format '{{.Names}}' | grep -i -E 'gesfin|fatura' | tr '\n' ' ')"
echo "NOT: backend son 2 gün içeri alma günlüğü: $(docker logs $B --since 48h 2>&1 | grep -i -E 'drive|imap|mail|ingest|import|extract|yeni fatura' | grep -v -i -E 'password|token|secret|bearer' | tail -8 | cut -c1-160 | tr '\n' '¦')"
true
