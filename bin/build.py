#!/usr/bin/env python3
"""Usage: build.py <project dir>
Reads script/script.json, makes one voice clip per sentence (voice/NN.wav; missing ones via the local
placeholder TTS), joins them into remotion/public/voice.wav and writes remotion/public/project.json with
one scene + one caption (sub-language line included) per sentence. Images: remotion/public/NN.(png|jpg|mp4),
otherwise a placeholder card with the prompt is generated."""
import glob, json, os, subprocess, sys

P = os.path.abspath(sys.argv[1]); BIN = os.path.dirname(os.path.abspath(__file__))
script = json.load(open(f"{P}/script/script.json"))
pub, vdir = f"{P}/remotion/public", f"{P}/voice"; os.makedirs(vdir, exist_ok=True)
GAP = 0.3  # seconds of silence after each sentence
run = lambda *a: subprocess.run(a, check=True, capture_output=True)
dur = lambda f: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                     check=True, capture_output=True, text=True).stdout)

scenes, caps, parts, t = [], [], [], 0.0
for i, s in enumerate(script["sentences"], 1):
    n = f"{i:02}"
    v = next(iter(sorted(glob.glob(f"{vdir}/{n}.*"))), None)
    if not v:  # free Piper voice; drop a recorded voice/NN.* to override
        v = f"{vdir}/{n}.wav"; run(f"{BIN}/tts-local.sh", s.get("tts", s["de"]), v)  # "tts" = phonetic spelling for the voice only
    pad = f"{vdir}/.{n}_pad.wav"
    run("ffmpeg", "-y", "-v", "error", "-i", v, "-af", f"aresample=48000,apad=pad_dur={GAP}", "-ac", "2", pad)
    d = dur(pad); parts.append(pad)
    img = next(iter(glob.glob(f"{pub}/{n}.mp4") + glob.glob(f"{pub}/{n}.png") + glob.glob(f"{pub}/{n}.jpg")), None)  # a clip beats a photo
    if not img:
        img = f"{pub}/{n}.jpg"
        run("convert", "-size", "1080x1920", "gradient:#1a1a1a-#3a2a1a", "-fill", "#bbbbbb", "-font", "DejaVu-Sans",
            "-pointsize", "40", "-gravity", "north", "-size", "900x", "caption:" + f"SZENE {n}\n\n{s['prompt']}",
            "-geometry", "+0+250", "-composite", img)
    scenes.append({"src": os.path.basename(img), "seconds": round(d, 3), "zoom": "in" if i % 2 else "out"})
    caps.append({"start": round(t, 3), "end": round(t + d, 3), "text": s["en"], "sub": s["ar"]}); t += d

target = script.get("target_seconds", 0)
if t < target: scenes[-1]["seconds"] = round(scenes[-1]["seconds"] + target - t, 3); caps[-1]["end"] = target
with open(f"{vdir}/.list", "w") as f: f.writelines(f"file '{p}'\n" for p in parts)
run("ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{vdir}/.list", f"{pub}/voice.wav")
proj = {"scenes": scenes, "captions": caps, "voice": "voice.wav", "label": script.get("label")}
old = json.load(open(f"{pub}/project.json")) if os.path.exists(f"{pub}/project.json") else {}
proj.update({k: old[k] for k in ("music", "musicVolume") if k in old})  # keep music chosen by hand
json.dump(proj, open(f"{pub}/project.json", "w"), ensure_ascii=False, indent=1)
assert len(scenes) == len(caps) == len(script["sentences"])
print(f"{len(scenes)} scenes, voice {t:.1f}s, video {max(t, target):.1f}s" + ("  WARNING: longer than target" if target and t > target else ""))
