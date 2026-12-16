#!/usr/bin/env python3
"""Schnittliste Folge 1 -> remotion/public/project.json. Untertitel-Zeiten relativ zum Clip (aus Whisper-Transkript der Clips)."""
import json, os

# (datei, ab sekunde, dauer, schwarzweiss, [(von, bis, EN, AR) relativ zum Clip-Anfang der Datei])
CUTS = [
    ("01.mp4", 0, 6.0, False, [(0, 3.4, "1900: three men vanished from an island.", "عام 1900 اختفى ثلاثة رجال من جزيرة."),
                                (3.4, 6.0, "They have never been found.", "ولم يُعثر عليهم حتى اليوم.")]),
    ("02.mp4", 0, 6.3, False, [(0, 6.2, "No flag. And no one at the landing.", "لا عَلَم. ولا أحد عند المرسى.")]),
    ("03.mp4", 1.0, 6.5, False, [(3.2, 6.6, "Something's wrong. I'm going up alone.", "هناك شيء غير طبيعي. سأصعد وحدي.")]),
    ("04.mp4", 0, 7.4, False, [(0, 7.3, "Ducat? Marshall? … MacArthur!", "دوكات؟ مارشال؟ … ماك آرثر!")]),
    ("05.mp4", 0, 5.8, False, [(0, 3.0, "The ashes are cold.", "الرماد بارد."), (3.6, 5.7, "For days.", "منذ أيام.")]),
    ("06.mp4", 1.6, 5.2, False, [(2.0, 4.6, "One of them went out without a coat.", "أحدهم خرج بلا معطف."),
                                  (4.6, 6.7, "In this storm?", "في هذه العاصفة؟")]),
    ("07.mp4", 0, 5.0, True, [(0, 2.4, "To the west side! Quick!", "إلى الجهة الغربية! بسرعة!")]),
    ("09.mp4", 0, 7.0, False, [(0, 2.4, "They're gone!", "لقد اختفوا!"), (2.8, 5.6, "All three of them!", "الثلاثة جميعًا!")]),
    ("08.mp4", 0, 7.8, False, [(0, 4.4, "The last entry … December 15th.", "آخر تدوين … ١٥ ديسمبر."),
                                (4.8, 7.7, "After that – nothing.", "بعد ذلك… لا شيء.")]),
    ("end.png", 0, 3.0, False, [(0, 3.0, "What happened on the west side?", "ماذا حدث في الجهة الغربية؟")]),
]

scenes, caps, t = [], [], 0.0
for src, start, dur, bw, lines in CUTS:
    scenes.append({"src": src, "seconds": dur, "start": start, "bw": bw, "audio": src.endswith(".mp4")})
    for a, b, en, ar in lines:
        a, b = max(a - start, 0), min(b - start, dur)  # clip time -> time inside the cut
        assert b > a, (src, en)
        caps.append({"start": round(t + a, 2), "end": round(t + b, 2), "text": en, "sub": ar})
    t += dur

proj = {"scenes": scenes, "captions": caps, "label": "FLANNAN ISLES · PART 1",
        "hook": {"lines": ["1900 verschwanden drei Männer von einer Insel.", "Bis heute hat man sie nicht gefunden."], "until": 4.0}}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../remotion/public/project.json")
json.dump(proj, open(out, "w"), ensure_ascii=False, indent=1)
print(f"{len(scenes)} Einstellungen, {t:.1f} s")
