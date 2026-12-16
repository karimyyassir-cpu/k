import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame} from 'remotion';

// Drama variant of the template: clips keep their own sound (audio), can be trimmed (start) and shown in black-and-white (bw);
// a hook text sits on top until hook.until, then the series stamp (label) takes its place.
type Scene = {src: string; seconds: number; zoom?: 'in' | 'out'; start?: number; bw?: boolean; audio?: boolean};
type Caption = {start: number; end: number; text: string; sub?: string};
export type ShortProps = {scenes: Scene[]; captions: Caption[]; voice?: string; music?: string; musicVolume?: number; label?: string;
  hook?: {lines: string[]; until: number}};

const FPS = 30, FADE = 4; // short crossfade: hard-cut feel of a drama
export const totalFrames = (p: ShortProps) => Math.max(1, Math.round(p.scenes.reduce((s, x) => s + x.seconds, 0) * FPS));

const SceneView = ({s, frames}: {s: Scene; frames: number}) => {
  const f = useCurrentFrame();
  const z = s.zoom ? interpolate(f, [0, frames], s.zoom === 'out' ? [1.15, 1] : [1, 1.15]) : 1;
  const op = interpolate(f, [0, FADE, frames - FADE, frames], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const style = {width: '100%', height: '100%', objectFit: 'cover' as const, transform: `scale(${z})`, filter: s.bw ? 'grayscale(1) contrast(1.15)' : undefined};
  return <AbsoluteFill style={{opacity: op}}>
    {/\.(mp4|mov|webm)$/i.test(s.src)
      ? <OffthreadVideo src={staticFile(s.src)} style={style} muted={!s.audio} startFrom={Math.round((s.start ?? 0) * FPS)} />
      : <Img src={staticFile(s.src)} style={style} />}
  </AbsoluteFill>;
};

const outline = {WebkitTextStroke: '10px black', paintOrder: 'stroke fill', textShadow: '0 6px 18px rgba(0,0,0,.8)'} as const;

const Captions = ({captions}: {captions: Caption[]}) => {
  const t = useCurrentFrame() / FPS;
  const c = captions.find((c) => t >= c.start && t < c.end);
  if (!c) return null;
  return <AbsoluteFill style={{justifyContent: 'flex-end', alignItems: 'center', paddingBottom: 380}}>
    <div style={{whiteSpace: "nowrap", textAlign: "center", fontFamily: "\"Inter Display Black\", \"Inter Display\", \"DejaVu Sans\", sans-serif", fontWeight: 900, fontSize: 46, lineHeight: 1.15,
      color: 'white', ...outline}}>{c.text}</div>
    {c.sub && <div dir="rtl" style={{whiteSpace: "nowrap", marginTop: 12, textAlign: "center", fontFamily: "\"Noto Sans Arabic\", sans-serif", fontWeight: 700, fontSize: 44,
      lineHeight: 1.3, color: '#ffe066', WebkitTextStroke: '8px black', paintOrder: 'stroke fill'}}>{c.sub}</div>}
  </AbsoluteFill>;
};

const Top = ({hook, label}: {hook?: ShortProps['hook']; label?: string}) => {
  const t = useCurrentFrame() / FPS;
  const font = {fontFamily: '"Inter Display Black", "Inter Display", sans-serif', fontWeight: 900, textAlign: 'center' as const};
  if (hook && t < hook.until) return <AbsoluteFill style={{alignItems: 'center', paddingTop: 230}}>
    {hook.lines.map((l, i) => <div key={i} style={{...font, maxWidth: 960, fontSize: 68, lineHeight: 1.15, color: i ? '#ffd400' : 'white', ...outline}}>{l}</div>)}
  </AbsoluteFill>;
  if (!label) return null;
  return <AbsoluteFill style={{alignItems: 'center', paddingTop: 170}}>
    <div style={{...font, fontSize: 38, letterSpacing: 2, padding: '8px 22px', borderRadius: 10, background: 'rgba(0,0,0,.55)', color: 'white'}}>{label}</div>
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
    <Top hook={p.hook} label={p.label} />
    {p.voice && <Audio src={staticFile(p.voice)} />}
    {p.music && <Audio src={staticFile(p.music)} volume={p.musicVolume ?? 0.15} />}
  </AbsoluteFill>;
};
