import {Composition} from 'remotion';
import {Short} from './Short';
export const Kok = () => (
  <Composition id="Short" component={Short} durationInFrames={450} fps={30} width={1080} height={1920} />
);
