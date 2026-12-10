# Nasıl Yapıldı · Baraj serisi (ilk bölüm: Atatürk Barajı)

Kodla 3D yapım animasyonu (three.js + headless Chrome), telifsiz, ücretsiz.
- `web/baraj.js` · arazi (tabakalı kalker vadi), derivasyon tünelleri (kesit), kil çekirdek + kaya dolgu gövde katman katman,
  kamyonlar, santral + 8 türbin (kesit), su tutma ve göl, iletim hattı. Zaman çizelgesi `state()`, kamera `CAM`.
- Seslendirme: `icerik/dugum/ses_kuyruk/NY_BARAJ_ATATURK.json` (Chatterbox, düğüm serisiyle aynı ses), sessizlik kırpılır, ×1.08.
- `ses.py dur.json <anlatim_onek> mix.wav` · kodla müzik (Dm-Bb-F-C) + efekt (nehir, kazı, kamyon, göl dolumu, elektrik) + anlatım.
- `render.py <cikti.mp4>` · `SC=0.5` önizleme, `SC=1` final. `DUR` = dur.json.
Kaynaklar: DSİ/AA (1983 başlangıç, 13.01.1990 su tutma, 9.000 çalışan), Structurae (169 m, 84,5 milyon m³, 2.400 MW, 817 km²), Küre Ansiklopedi (8,9 milyar kWh).
