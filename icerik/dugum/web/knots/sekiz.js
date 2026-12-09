// Sekiz düğümü (figure-eight stopper). z: +1 üstten, -1 alttan geçer.
const P = [
  [500,-520,0],[500,120,0],[500,250,1],[500,330,0],[500,400,-1],[500,470,0],
  [510,560,0],[580,600,0],[625,530,0],[615,450,0],[560,405,0],[500,395,1],[440,385,0],
  [410,320,0],[440,260,-1],[500,245,-1],[560,245,0],[600,290,0],[595,360,0],[575,415,1],
  [565,490,0],[555,590,-1],[545,680,0],[540,760,0]];
const C = [540, 420], F = 0.47;
const TIGHT = P.map((p, i) => {
  if (i < 2) return [p[0], p[1]];
  if (i >= 22) return [[535, 560], [532, 660]][i - 22];
  return [C[0] + (p[0] - C[0]) * F, C[1] + (p[1] - C[1]) * F];
});
const STEPS = [
  [3, 12, '1. Uçla bir ilmek yap'],
  [12, 16, '2. Ana halatın arkasından dolaştır'],
  [16, 19, '3. Öne getir, ilmeğe üstten sok'],
  [19, 23, '4. Alttan çıkar: 8 şekli hazır'],
];
export default {
  P, TIGHT, STEPS,
  view: { ty: -0.6, d: 12.5, tx: 0.25 },
  title: 'SEKİZ DÜĞÜMÜ', sub: 'Halat elinden kaçmasın', usageSub: 'Sekiz düğümü',
  tightCap: 'Uçlardan çekip sıkıştır', endCap: 'Bitmiş hali: sağlam durdurucu',
  USAGE: [
    ['pulley', 'Halat makaradan kaçmasın', { v: true, at: [500, 150], dx: 0.82, d: 15, tz: 0.9 }],
    ['plate', 'Delikten çıkmasın', { v: true, at: [500, 265], d: 13, tz: 0.6 }],
    ['fairlead', 'Teknede halat ucunda emniyet', { v: true, at: [500, 230], d: 12, tz: 0.6 }],
  ],
};
