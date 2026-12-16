# FLANNAN ISLES · Folge 1 – „Niemand am Anleger“

Wahre Geschichte: Am 26. Dezember 1900 erreicht das Versorgungsschiff *Hesperus* die Flannan Isles (Äußere Hebriden, Schottland).
Die drei Leuchtturmwärter James Ducat, Thomas Marshall und Donald MacArthur sind verschwunden. Belegt (Bericht von Robert Muirhead, Northern Lighthouse Board, Jan. 1901):
keine Flagge, niemand am Anleger, Betten leer, Uhr stehen geblieben, Feuer seit Tagen aus, ein Ölzeug hängt noch am Haken, letzter Eintrag auf der Schiefertafel: 15. Dezember, morgens.
Die Rückblende (Sturm an der Westseite) ist eine Nachstellung der gängigsten Erklärung, kein Beleg.

Format: 9:16, 60 s, Deutsch gesprochen, Untertitel Englisch (weiß) + Arabisch (gelb), Veo 3.1 Lite (Ton + Lippensynchronität).

**Umgesetzt (9 Einstellungen + Endkarte):** Shots 01, 02, 03, 05, 06, 07, 08, 09, 12 der Liste unten (Clip-Dateien 01–09); 04, 10, 11 entfallen. Schnittliste: `script/schnitt.py`. Verbrauch: ca. 12.500 ElevenLabs-Credits (inkl. Probe-Clip).

**Hook (0–4 s, oben):** „1900 verschwanden drei Männer von einer Insel.“ (weiß) / „Bis heute hat man sie nicht gefunden.“ (gelb)
**Stempel (danach durchgehend, oben):** `FLANNAN ISLES · PART 1`

## Figuren (in jedem Prompt wortgleich)

- **JOSEPH MOORE** – Ersatzwärter, ca. 40, schottisch, wettergegerbtes Gesicht, kurzer dunkelbrauner Vollbart, graublaue Augen, dunkelblaue Wolljacke (Peacoat) mit hochgeschlagenem Kragen, dunkle Schiebermütze.
- **KAPITÄN JAMES HARVIE** – ca. 55, kräftig, dichter grauer Vollbart, schwarzer Kapitänsmantel mit Messingknöpfen, schwarze Schirmmütze.
- **JAMES DUCAT** (nur Rückblende) – Oberwärter, ca. 43, dunkler Schnurrbart, Leuchtturm-Uniformjacke mit Schirmmütze.
- **MARSHALL & MacARTHUR** (nur Rückblende) – zwei Wärter, ca. 30 und 40, Ölzeug bzw. Hemdsärmel.

## Shotliste

| # | Dauer | Einstellung | Inhalt | Dialog / Ton |
|---|---|---|---|---|
| 01 | 6 s | Totale, Drohne | Dampfschiff *Hesperus* in grauer, rauer See vor steiler Felsinsel mit Leuchtturm, Wintermorgen | Wind, Wellen, Schiffshorn |
| 02 | 8 s | Nah, Harvie an Deck | späht mit Fernglas zur Insel, senkt es | Harvie: „Keine Flagge. Und niemand am Anleger.“ |
| 03 | 8 s | Nah, Moore an der Reling | schaut hoch zum Leuchtturm, entschlossen | Moore: „Da stimmt was nicht. Ich geh allein hoch.“ |
| 04 | 6 s | Halbtotale | Moore steigt die lange, nasse Steintreppe an der Klippe hinauf, Wind zerrt an der Jacke | Atmen, Wind, Möwen |
| 05 | 8 s | Halbnah, Tür | Moore stößt die Tür des Wärterhauses auf, ruft hinein | Moore: „Ducat? Marshall? … MacArthur!“ – Stille |
| 06 | 8 s | Nah, Küche | kalter Herd, Wanduhr steht still; Moore berührt die Asche | Moore (leise): „Die Asche ist kalt. Seit Tagen.“ |
| 07 | 8 s | Detail → Nah | Haken an der Wand: ein Ölzeug hängt noch da; Moore starrt darauf | Moore: „Einer ist ohne Mantel raus. Bei diesem Sturm?“ |
| 08 | 6 s | **Schwarzweiß-Rückblende**, Totale | 15. Dezember: drei Wärter rennen im Orkan zur Westklippe, Brecher schlagen hoch, einer in Hemdsärmeln | Ducat (schreit): „Zur Westseite! Schnell!“ |
| 09 | 8 s | Halbnah, Klippe | Moore oben an der Treppe, ruft zum Boot hinunter | Moore: „Sie sind weg! Alle drei!“ |
| 10 | 6 s | Nah, Harvie | Harvie im Ruderboot, grimmig | Harvie: „Sucht jede Klippe ab. Jede!“ |
| 11 | 6 s | Totale | Männer suchen an der Westseite: verbogenes Geländer, zerfetzte Seile, Dämmerung | Wind, Rufe in der Ferne |
| 12 | 8 s | Nah, nachts, Lampenlicht | Moore allein, liest die Schiefertafel, blickt dann zum Fenster in den Sturm | Moore: „Der letzte Eintrag … 15. Dezember. Danach – nichts.“ → Schwarz |

**Ende (Textkarte, 2 s):** „Was geschah an der Westseite? · PART 2“

Summe Rohmaterial ≈ 86 s → Schnitt auf ca. 60 s (jeder Clip wird auf seinen Kern gekürzt).

## Produktion

1. Referenzbilder (Gemini 3.1 Flash Image): Moore, Harvie, Insel/Leuchtturm
2. Clips 01–12 mit Veo 3.1 Lite, 9:16, 720p; Clips mit Figuren mit Referenzbildern (dann immer 8 s), Clip 08 als Schwarzweiß-Prompt und zusätzlich entsättigt im Schnitt
3. Ablage als `remotion/public/01.mp4` … `12.mp4`
4. Schnitt in Remotion: Hook, Stempel, einzeilige Untertitel, Endkarte → `bin/export.sh` → `bin/qc.sh`
