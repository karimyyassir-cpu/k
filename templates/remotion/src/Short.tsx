import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame} from 'remotion';

type Scene = {src: string; seconds: number; zoom?: 'in' | 'out'};
type Caption = {start: number; end: number; text: string; sub?: string};
export type ShortProps = {scenes: Scene[]; captions: Caption[]; voice?: string; music?: string; musicVolume?: number; label?: string};

const FPS = 30, FADE = 10; // FADE frames of crossfade between scenes
export const totalFrames = (p: ShortProps) => Math.max(1, Math.round(p.scenes.reduce((s, x) => s + x.seconds, 0) * FPS));

const SceneView = ({s, frames}: {s: Scene; frames: number}) => {
  const f = useCurrentFrame();
  const z = interpolate(f, [0, frames], s.zoom === 'out' ? [1.15, 1] : [1, 1.15]);
  const op = interpolate(f, [0, FADE, frames - FADE, frames], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const style = {width: '100%', height: '100%', objectFit: 'cover' as const, transform: `scale(${z})`};
  return <AbsoluteFill style={{opacity: op}}>
    {/\.(mp4|mov|webm)$/i.test(s.src) ? <OffthreadVideo src={staticFile(s.src)} style={style} muted /> : <Img src={staticFile(s.src)} style={style} />}
  </AbsoluteFill>;
};

const Captions = ({captions}: {captions: Caption[]}) => {
  const t = useCurrentFrame() / FPS;
  const c = captions.find((c) => t >= c.start && t < c.end);
  if (!c) return null;
  return <AbsoluteFill style={{justifyContent: 'flex-end', alignItems: 'center', paddingBottom: 420}}>
    <div style={{maxWidth: 900, textAlign: 'center', fontFamily: '"Inter Display Black", "Inter Display", "DejaVu Sans", sans-serif', fontWeight: 900, fontSize: 76, lineHeight: 1.15,
      color: 'white', WebkitTextStroke: '10px black', paintOrder: 'stroke fill', textShadow: '0 6px 18px rgba(0,0,0,.8)'}}>{c.text}</div>
    {c.sub && <div dir="rtl" style={{maxWidth: 900, marginTop: 18, textAlign: 'center', fontFamily: '"Noto Sans Arabic", sans-serif', fontWeight: 700, fontSize: 58,
      lineHeight: 1.3, color: '#ffe066', WebkitTextStroke: '8px black', paintOrder: 'stroke fill'}}>{c.sub}</div>}
  </AbsoluteFill>;
};

export const Short = (p: ShortProps) => {
  let from = 0;
  return <AbsoluteFill style={{backgroundColor: 'black'}}>
    {p.scenes.map((s, i) => {
      const frames = Math.round(s.seconds * FPS);
      const start = Math.max(0, from - (i ? FADE : 0)); from += frames;
      return <Sequence key={i} from={start} durationInFrames={frames + (i ? FADE : 0)}><SceneView s={s} frames={frames + (i ? FADE : 0)} /></Sequence>;
    })}
    <Captions captions={p.captions} />
    {p.label && <div style={{position: 'absolute', top: 150, right: 40, padding: '8px 16px', borderRadius: 8, background: 'rgba(0,0,0,.55)',
      color: 'white', fontFamily: '"Inter Display", sans-serif', fontSize: 30}}>{p.label}</div>}
    {p.voice && <Audio src={staticFile(p.voice)} />}
    {p.music && <Audio src={staticFile(p.music)} volume={p.musicVolume ?? 0.15} />}
  </AbsoluteFill>;
};
