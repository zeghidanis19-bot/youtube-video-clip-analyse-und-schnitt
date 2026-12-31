# youtube-video-clip-analyse-und-schnitt

Analysiert ein YouTube-Video, wählt die 10 besten Stellen (je ≥ 70 s) mit Virality-Score aus und schneidet sie ins Hochformat 9:16 (1080×1920) für TikTok, Reels und Shorts.

Aktuelles Video: „How to study like top 1%“ – https://www.youtube.com/watch?v=2sHqutl8Pmk
Ergebnis und Bewertung: [`clips/CLIPS.md`](clips/CLIPS.md)

## Aufbau
| Pfad | Inhalt |
|---|---|
| `clip_tools/clips.csv` | Schnittliste: Rang, Start, Ende (s), Score, Name |
| `clip_tools/render_all.sh` | rendert alle Clips aus `clips.csv` nach `clips/` |
| `clip_tools/cut_vertical.sh` | schneidet einen Clip nach 9:16 (`crop` = mittiger Zuschnitt, `blur` = ganzes Bild auf unscharfem Hintergrund) |
| `clip_tools/phrase_times.py` | wortgenaue Zeitstempel aus YouTube-Untertiteln (json3) |
| `clip_tools/transcribe.py` | Transkription mit faster-whisper, falls keine Untertitel vorhanden sind |
| `video_src/transcript.txt` | Transkript mit Zeitstempeln |
| `video_src/subs/s.en-orig.json3` | Original-Untertitel (Quelle für die Zeitstempel) |

## Benutzung
Voraussetzungen: `ffmpeg`, Python 3; für Transkription `pip install faster-whisper`.

```bash
yt-dlp -f "bv*[height<=1080]+ba/b" --merge-output-format mp4 -o video_src/source.mp4 "https://www.youtube.com/watch?v=2sHqutl8Pmk"
clip_tools/render_all.sh video_src/source.mp4 crop   # oder: blur
```

Das Video und die gerenderten Clips werden nicht eingecheckt (`.gitignore`).
