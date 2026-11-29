// motion-skills deneme: short-form-video (kanca→tutma→döngü, 9:16 güvenli alan),
// kinetic-typography (maske/karakter kademeli giriş, easeOutExpo), countdown-video (kare tabanlı sayaç),
// chart-animation (oransal büyüyen çubuk), caption-animation (kelime kelime vurgulu alt yazı).
import React from 'react';
import {AbsoluteFill, Easing, interpolate, Sequence, spring, useCurrentFrame, useVideoConfig} from 'remotion';

const FONT = '"DejaVu Sans", "Liberation Sans", sans-serif';
const EXPO = Easing.bezier(0.16, 1, 0.3, 1);
const BG = '#0b0f1a', ACC = '#ffcc00', ACC2 = '#38bdf8';

const VERI = [
  {sira: 5, ad: 'Ping An Finans Merkezi', yer: 'Shenzhen · Çin', m: 599},
  {sira: 4, ad: 'Abraj Al-Bait', yer: 'Mekke · S. Arabistan', m: 601},
  {sira: 3, ad: 'Şanghay Kulesi', yer: 'Şanghay · Çin', m: 632},
  {sira: 2, ad: 'Merdeka 118', yer: 'Kuala Lumpur · Malezya', m: 679},
  {sira: 1, ad: 'Burj Khalifa', yer: 'Dubai · BAE', m: 828},
];
const KANCA = 45, KISIM = 66, SON_BAS = KANCA + KISIM * 5; // 45 + 330 = 375 → 75 kare kapanış

// Maske ile yukarı kayan satır (kinetic-typography: mask reveal)
const Maske: React.FC<{gecikme: number; children: React.ReactNode; boy: number; renk?: string; agirlik?: number}> = ({gecikme, children, boy, renk = '#fff', agirlik = 800}) => {
  const f = useCurrentFrame();
  const y = interpolate(f - gecikme, [0, 16], [110, 0], {easing: EXPO, extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <div style={{overflow: 'hidden', lineHeight: 1.15, paddingBottom: '0.08em'}}>
      <div style={{transform: `translateY(${y}%)`, fontSize: boy, fontWeight: agirlik, color: renk, letterSpacing: '-0.02em'}}>{children}</div>
    </div>
  );
};

// Karakter kademeli giriş (20–40 ms ≈ 1 kare aralık)
const Harfler: React.FC<{metin: string; boy: number; renk: string; gecikme?: number}> = ({metin, boy, renk, gecikme = 0}) => {
  const f = useCurrentFrame();
  return (
    <div aria-label={metin} style={{display: 'flex', justifyContent: 'center', fontSize: boy, fontWeight: 900, color: renk, letterSpacing: '-0.03em', fontVariantNumeric: 'tabular-nums'}}>
      {metin.split('').map((c, i) => {
        const t = f - gecikme - i * 1;
        const o = interpolate(t, [0, 8], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
        const y = interpolate(t, [0, 12], [60, 0], {easing: EXPO, extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
        const b = interpolate(t, [0, 10], [10, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
        return <span key={i} aria-hidden style={{display: 'inline-block', opacity: o, transform: `translateY(${y}px)`, filter: `blur(${b}px)`, whiteSpace: 'pre'}}>{c}</span>;
      })}
    </div>
  );
};

// Kelime kelime vurgulu alt yazı (caption-animation: tek vurgu rengi, 2–4 kelime)
const AltYazi: React.FC<{kelimeler: string[]; basla: number; aralik: number}> = ({kelimeler, basla, aralik}) => {
  const f = useCurrentFrame();
  return (
    <div style={{position: 'absolute', left: 90, right: 90, top: 1420, display: 'flex', flexWrap: 'wrap', justifyContent: 'center', gap: '0 18px'}}>
      {kelimeler.map((k, i) => {
        const a = basla + i * aralik;
        const gor = f >= a;
        const aktif = f >= a && f < a + aralik + 4;
        const s = interpolate(f - a, [0, 6], [0.7, 1], {easing: EXPO, extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
        return <span key={i} style={{opacity: gor ? 1 : 0, transform: `scale(${s})`, display: 'inline-block', fontSize: 64, fontWeight: 900,
          color: aktif ? BG : '#fff', background: aktif ? ACC : 'transparent', borderRadius: 14, padding: '2px 14px'}}>{k}</span>;
      })}
    </div>
  );
};

// Kare tabanlı sayaç (countdown-video kuralı: sayı kareden hesaplanır)
const Sayac: React.FC<{hedef: number; sure: number}> = ({hedef, sure}) => {
  const f = useCurrentFrame();
  const p = interpolate(f, [4, sure], [0, 1], {easing: Easing.out(Easing.cubic), extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return <span style={{fontVariantNumeric: 'tabular-nums'}}>{Math.round(hedef * p)}</span>;
};

const Kanca: React.FC = () => {
  const f = useCurrentFrame();
  const zoom = interpolate(f, [0, 45], [1.18, 1], {easing: EXPO, extrapolateRight: 'clamp'}); // ani yakınlaştırma (pattern interrupt)
  return (
    <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', transform: `scale(${zoom})`}}>
      <div style={{textAlign: 'center'}}>
        <Harfler metin="828 m" boy={250} renk={ACC} />
        <Maske gecikme={10} boy={78}>Sence kaçıncı sırada?</Maske>
      </div>
    </AbsoluteFill>
  );
};

const Bina: React.FC<{d: typeof VERI[number]}> = ({d}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const giris = spring({frame: f, fps, config: {damping: 14, stiffness: 160}});
  const cubuk = interpolate(f, [6, 40], [0, d.m / 828], {easing: EXPO, extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const cikis = interpolate(f, [KISIM - 8, KISIM], [0, -140], {easing: Easing.in(Easing.cubic), extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const MAXH = 760;
  return (
    <AbsoluteFill style={{transform: `translateX(${cikis}px)`, opacity: interpolate(f, [KISIM - 8, KISIM], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})}}>
      {/* sıra numarası: yaylı giriş */}
      <div style={{position: 'absolute', top: 260, left: 90, fontSize: 210, fontWeight: 900, color: d.sira === 1 ? ACC : ACC2,
        transform: `scale(${giris}) rotate(${(1 - giris) * -12}deg)`, transformOrigin: 'left center'}}>#{d.sira}</div>
      {/* çubuk grafik: yükseklik gerçek orana göre */}
      <div style={{position: 'absolute', right: 110, bottom: 1920 - 1330, width: 170, height: MAXH * cubuk,
        background: `linear-gradient(180deg, ${d.sira === 1 ? ACC : ACC2}, #1e293b)`, borderRadius: '18px 18px 0 0'}} />
      <div style={{position: 'absolute', right: 110, top: 1330, width: 170, height: 6, background: '#475569'}} />
      <div style={{position: 'absolute', left: 90, top: 560, width: 620}}>
        <Maske gecikme={4} boy={74}>{d.ad}</Maske>
        <Maske gecikme={9} boy={42} renk="#94a3b8" agirlik={600}>{d.yer}</Maske>
        <div style={{marginTop: 40, fontSize: 150, fontWeight: 900, color: '#fff'}}><Sayac hedef={d.m} sure={40} /><span style={{fontSize: 70, color: '#94a3b8'}}> m</span></div>
      </div>
    </AbsoluteFill>
  );
};

const Kapanis: React.FC = () => {
  const f = useCurrentFrame();
  const o = interpolate(f, [60, 75], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}); // döngü: başa karanlıkla bağlanır
  return (
    <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', opacity: o}}>
      <div style={{textAlign: 'center'}}>
        <Maske gecikme={0} boy={86}>Tahminin tuttu mu?</Maske>
        <Maske gecikme={6} boy={60} renk={ACC}>Yorumlara yaz 👇</Maske>
      </div>
    </AbsoluteFill>
  );
};

export const Short: React.FC = () => {
  const f = useCurrentFrame();
  const ilerleme = f / 450;
  return (
    <AbsoluteFill style={{background: `radial-gradient(circle at 50% 35%, #16203a, ${BG} 70%)`, fontFamily: FONT}}>
      <Sequence durationInFrames={KANCA}><Kanca /></Sequence>
      {VERI.map((d, i) => (
        <Sequence key={d.sira} from={KANCA + i * KISIM} durationInFrames={KISIM}><Bina d={d} /></Sequence>
      ))}
      <Sequence from={SON_BAS}><Kapanis /></Sequence>
      <AltYazi kelimeler={['Dünyanın', 'en', 'yüksek', '5', 'binası']} basla={2} aralik={7} />
      {/* ilerleme çubuğu (tutma) */}
      <div style={{position: 'absolute', top: 150, left: 90, right: 90, height: 8, background: '#1e293b', borderRadius: 4}}>
        <div style={{width: `${ilerleme * 100}%`, height: '100%', background: ACC, borderRadius: 4}} />
      </div>
    </AbsoluteFill>
  );
};
