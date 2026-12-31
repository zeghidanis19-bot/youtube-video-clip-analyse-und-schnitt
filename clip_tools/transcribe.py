# Usage: python3 -I transcribe.py <video> <out_dir>
import sys, json, os
from faster_whisper import WhisperModel
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=4)
segs, info = m.transcribe(src, vad_filter=True, beam_size=1)
rows = []
with open(os.path.join(out, "transcript.txt"), "w") as f:
    for s in segs:
        rows.append({"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip()})
        mm, ss = divmod(int(s.start), 60); hh, mm = divmod(mm, 60)
        f.write(f"[{hh:02d}:{mm:02d}:{ss:02d}] {s.text.strip()}\n")
json.dump({"language": info.language, "segments": rows}, open(os.path.join(out, "transcript.json"), "w"), ensure_ascii=False)
print("language:", info.language, "segments:", len(rows))
