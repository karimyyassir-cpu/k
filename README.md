# KI-Videostudio

## Ordner
- `bin/` – Werkzeuge (siehe unten)
- `templates/remotion/` – Remotion-Vorlage 1080×1920, 30 FPS (Szenen mit Ken-Burns-Zoom, Überblendungen, Untertitel, Stimme, Musik)
- `projects/JJJJ-MM-TT_name/` – ein Ordner pro Video: `source/` (Originale, werden nie verändert), `research/`, `script/`, `remotion/`, `render/`, `qc/`
- `assets/` – Musik, Soundeffekte, Schriften (nur lizenzfreies Material)
- `exports/` – fertige MP4s

## Ablauf
1. `bin/new-project.sh <name>` legt ein Projekt an
2. Bilder/Clips nach `remotion/public/` kopieren (Originale bleiben in `source/`)
3. Stimme (danach Untertitel mit `bin/subtitles.py`, siehe unten): `bin/tts-local.sh "Text" remotion/public/voice.wav` (offline, roboterhaft, nur als Platzhalter) oder eine bezahlte API (vorher Zustimmung)
4. `remotion/public/project.json` füllen:
   `{"scenes":[{"src":"s1.jpg","seconds":3,"zoom":"in"}],"captions":[{"start":0,"end":2,"text":"…"}],"voice":"voice.wav","music":"bg.mp3","musicVolume":0.15}`
5. Rendern: `cd remotion && npx remotion render Short ../render/raw.mp4`
6. Exportieren: `bin/export.sh render/raw.mp4 ../../exports/name.mp4` → H.264/AAC, 1080×1920, 30 FPS, −14 LUFS, überschreibt nie
7. Prüfen: `bin/qc.sh exports/name.mp4 projects/…/qc` → Spezifikation, Lautheit, Schwarzbilder, ein Bild alle 2 s und ein Kontaktbogen

Vorschau im Browser: `cd remotion && npx remotion studio`

## Neue Sitzung
`./setup.sh` installiert alle Werkzeuge neu (das Whisper-Modell lädt beim ersten Aufruf von Hugging Face).

## Untertitel automatisch
`bin/subtitles.py remotion/public/voice.wav remotion/public/project.json [de]` → Whisper-Wort-Zeitstempel, maximal 3 Wörter pro Einblendung, schreibt `captions` in die project.json und eine .srt neben die Audiodatei.

## Video aus Drehbuch bauen
`script/script.json` (Sätze auf DE mit EN- und AR-Untertitel, Quelle und Bild-Prompt pro Satz) → `bin/build.py <projektordner>` erzeugt Stimme, Szenen und Untertitel. Echte Sprachaufnahmen als `voice/NN.*`, Bilder als `remotion/public/NN.png|jpg|mp4` ablegen, dann erneut bauen.
