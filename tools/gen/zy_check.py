# ZyoN — static checks on the instance packs: JSON parses, every `function zy:...` exists, every objective is created.
import json, os, re, glob
INST = r"C:\Users\chris\curseforge\minecraft\Instances\Zyon Origin [1.21.1]"
D = os.path.join(INST, "datapacks", "ZyoN", "data"); RP = os.path.join(INST, "datapacks", "ZyoN", "assets")
def norm(p): return p.replace(chr(92), "/")
bad = 0
for p in glob.glob(D + "/**/*.json", recursive=True) + glob.glob(RP + "/**/*.json", recursive=True):
    try: json.load(open(p, encoding="utf-8"))
    except Exception as e: print("JSON", p, e); bad += 1
fns = set()
for p in glob.glob(D + "/*/function/**/*.mcfunction", recursive=True):
    p = norm(p); ns = p.split("/data/")[1].split("/")[0]; rel = p.split("/function/")[1][:-11]; fns.add(f"{ns}:{rel}")
for p in glob.glob(D + "/**/*.mcfunction", recursive=True) + glob.glob(D + "/**/*.json", recursive=True):
    s = open(p, encoding="utf-8").read()
    for m in re.finditer(r"function (#?[a-z0-9_]+:[a-z0-9_/]+)", s):
        r = m.group(1)
        if not r.startswith(("#", "minecraft:")) and r not in fns: print("MISSING", r, "in", norm(p).split("/data/")[1]); bad += 1
load = open(os.path.join(D, "zy", "function", "load.mcfunction"), encoding="utf-8").read()
objs = set(re.findall(r"objectives add (\S+)", load)); cand = set()
for p in glob.glob(D + "/zy/**/*.mcfunction", recursive=True):
    cand |= set(re.findall(r"(?:score \S+ |players \w+ \S+ |operation \S+ |scores=\{|, ?)(zy\.[a-z0-9]+)(?=[ =}\.,])", open(p, encoding="utf-8").read()))
for p in glob.glob(D + "/zy/powers/**/*.json", recursive=True):
    cand |= set(re.findall(r'"objective": "(zy\.[a-z0-9]+)"', open(p, encoding="utf-8").read()))
miss = sorted(o for o in cand - objs if not re.match(r"zy\.(cur|mine|owned|s\d|m|z|tgt|src|iso|lsel|hb\d+|resist|reject)$", o))
print("objectives not created:", miss)
print("problems:", bad)
