#!/usr/bin/env python3
"""Usage: subtitles.py <voice audio> <project.json> [lang]
Transcribes with Whisper (word timestamps), writes captions (max 3 words each) into project.json
and an .srt next to the audio."""
import json, os, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel

audio, project = sys.argv[1], sys.argv[2]
lang = sys.argv[3] if len(sys.argv) > 3 else "de"
# Decode with ffmpeg: the installed PyAV is incompatible with faster-whisper's own decoder
pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", audio, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                     check=True, capture_output=True).stdout
os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
segs, _ = WhisperModel("small", device="cpu", compute_type="int8").transcribe(
    np.frombuffer(pcm, np.float32), language=lang, word_timestamps=True)
words = [w for s in segs for w in s.words]

caps = []
for i in range(0, len(words), 3):
    g = words[i:i + 3]
    caps.append({"start": round(g[0].start, 2), "end": round(g[-1].end, 2), "text": "".join(w.word for w in g).strip()})
for a, b in zip(caps, caps[1:]):  # hold each caption until the next one starts, no flicker
    a["end"] = b["start"]
assert all(c["start"] < c["end"] for c in caps), caps

p = json.load(open(project)); p["captions"] = caps
json.dump(p, open(project, "w"), ensure_ascii=False, indent=1)

ts = lambda t: f"{int(t // 3600):02}:{int(t % 3600 // 60):02}:{int(t % 60):02},{int(round(t % 1 * 1000)):03}"
with open(os.path.splitext(audio)[0] + ".srt", "w") as f:
    for n, c in enumerate(caps, 1):
        f.write(f"{n}\n{ts(c['start'])} --> {ts(c['end'])}\n{c['text']}\n\n")
print(f"{len(caps)} captions -> {project}")
for c in caps: print(c)
