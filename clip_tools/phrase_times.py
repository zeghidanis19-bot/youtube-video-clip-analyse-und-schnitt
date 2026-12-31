# Usage: python3 -I phrase_times.py <json3>  ; reads "start phrase || end phrase" lines on stdin
import json, sys, re
d = json.load(open(sys.argv[1]))
words = []
for e in d["events"]:
    for s in e.get("segs") or []:
        w = s.get("utf8", "").strip()
        for part in w.split():
            words.append(((e["tStartMs"] + s.get("tOffsetMs", 0)) / 1000, part))
norm = lambda x: re.sub(r"[^a-z0-9 ]", "", x.lower().replace("'", ""))
toks = [norm(w) for _, w in words]
keep = [k for k,t in enumerate(toks) if t]
words = [words[k] for k in keep]; toks = [toks[k] for k in keep]
def find(ph):
    p = norm(ph).split()
    for i in range(len(toks) - len(p) + 1):
        if toks[i:i+len(p)] == p: return i, i + len(p) - 1
    raise SystemExit("not found: " + ph)
for line in sys.stdin:
    if "||" not in line: continue
    a, b = [x.strip() for x in line.split("||")]
    i, _ = find(a); _, j = find(b)
    st = words[i][0]; en = words[j+1][0] if j + 1 < len(words) else 387.0
    print(f"{st:7.2f} {en:7.2f} {en-st:6.1f}s  {a[:40]}")
