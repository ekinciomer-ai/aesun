// Birleşik filmin açılış kancası (film parçası 1): 3. perdeden ileri atlama kesmeleri. Görüntü pumpkin-cati'den, altyazı ve ses bu klasörden.
import * as C6 from '../pumpkin-cati/story.js';
export const NAME = 'pumpkin-kanca';
export const FPS = 30;
export const DUR = 7.45;
export const CUES = [];
export const LOOK = C6.LOOK;
// [kanca başı, kanca sonu, 3. perdedeki karşılık]
const CUTS = [[0, 1.8, 17.3], [1.8, 3.05, 20.1], [3.05, 4.3, 7.0], [4.3, 7.45, 23.0]];
let env6 = [];
const map = t => { for (const [a, b, c] of CUTS) if (t < b) return c + (t - a); const [a, , c] = CUTS[CUTS.length - 1]; return c + (t - a); };
export async function setup(ctx) {
  const w6 = await (await fetch('/stories/pumpkin-cati/voice/words.json')).json();
  env6 = await (await fetch('/stories/pumpkin-cati/voice/env.json')).json();
  await C6.setup({ ...ctx, words: w6.words, env: env6 });
}
export function frame(t, ctx) { const look = C6.frame(map(t), { ...ctx, env: env6 }); look.blur = 0; return look; }
