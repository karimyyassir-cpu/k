#!/usr/bin/env python3
"""Schnittliste Folge 2 -> remotion/public/project.json. Untertitel-Zeiten relativ zum Clip (Whisper-Wortzeiten)."""
import json, os

# (datei, ab sekunde, dauer, schwarzweiss, [(von, bis, EN, AR) relativ zum Clip-Anfang der Datei])
CUTS = [
    ("01.mp4", 0, 8.0, False, [(0, 3.2, "A one-ton boulder had been moved.", "صخرة تزن طنًا… أُزيحت من مكانها."),
                                (3.3, 5.8, "The light must not go out.", "يجب ألّا ينطفئ الضوء.")]),
    ("02.mp4", 0, 8.0, False, [(0, 2.6, "This rock weighs over a ton.", "هذه الصخرة تزن أكثر من طن."),
                                (5.4, 7.4, "And yesterday it was somewhere else.", "وبالأمس كانت في مكان آخر.")]),
    ("03.mp4", 0, 8.0, False, [(0, 1.4, "The railing.", "الدرابزين."), (4.2, 7.0, "Bent like wire.", "مثنيّ كالسلك.")]),
    ("04.mp4", 0, 8.0, False, [(2.2, 3.7, "Even up here…", "حتى هنا في الأعلى…"),
                                (3.7, 5.6, "the sea tore the grass away.", "اقتلع البحر العشب.")]),
    ("05.mp4", 0, 8.0, True, [(0, 2.2, "Watch out – the wave!", "انتبهوا… الموجة!")]),
    ("06.mp4", 0, 8.0, False, [(0, 3.2, "They were swept away by a giant wave.", "جرفتهم موجة هائلة."),
                                (5.3, 7.3, "That's what I'll write in my report.", "هذا ما سأكتبه في تقريري.")]),
    ("07.mp4", 0, 8.0, False, [(0, 1.2, "Storm.", "عاصفة."), (2.7, 4.6, "Ducat is quiet.", "دوكات صامت."),
                                (5.6, 7.6, "MacArthur is crying.", "ماك آرثر يبكي.")]),
    ("end.png", 0, 4.0, False, [(0, 4.0, "These entries never existed.", "هذه التدوينات لم تكن موجودة قط.")]),
]

scenes, caps, t = [], [], 0.0
for src, start, dur, bw, lines in CUTS:
    scenes.append({"src": src, "seconds": dur, "start": start, "bw": bw, "audio": src.endswith(".mp4")})
    for a, b, en, ar in lines:
        a, b = max(a - start, 0), min(b - start, dur)  # clip time -> time inside the cut
        assert b > a, (src, en)
        caps.append({"start": round(t + a, 2), "end": round(t + b, 2), "text": en, "sub": ar})
    t += dur

proj = {"scenes": scenes, "captions": caps, "label": "FLANNAN ISLES · PART 2",
        "hook": {"lines": ["Ein tonnenschwerer Felsen war verschoben.", "Wer – oder was – war das?"], "until": 3.2}}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../remotion/public/project.json")
json.dump(proj, open(out, "w"), ensure_ascii=False, indent=1)
print(f"{len(scenes)} Einstellungen, {t:.1f} s")
