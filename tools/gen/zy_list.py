# ZyoN — the origin's name, readable everywhere (run AFTER zy_aim.py, before zy_doc.py; re-runnable).
# Why: the name used to be a picture made of custom-font glyphs (font zy:ui: -3 px, the navy "name_panel" band with a
# cyan block and a red bar, -88 px back, then the obfuscated glitch logo of font zy:glitch_logo). On the origin page it
# sat over the name plate like a banner. But Origins draws that same name component everywhere: in the "Random" origin
# list (ChooseOriginScreen builds randomOriginText from each origin's getName()), in /origin, in the chat... There the
# picture showed up as a highlighted navy bar with a broken red/cyan icon among plain grey names.
# Now the name is plain styled text, like every other origin: "ZyoN" in the brand colours (cyan, violet "o").
# The page header keeps ZyoN's own name plate (custom_gui name_plate.png), which draws behind the text by itself.
import json, os
INST = r"C:\Users\chris\curseforge\minecraft\Instances\Zyon Origin [1.21.1]"
OP = os.path.join(INST, "datapacks", "ZyoN", "data", "zy", "origins", "zyon.json")
CYAN, VIOLET = "#5AE6FF", "#A569F0"
NAME = {"text": "", "extra": [{"text": "Zy", "color": CYAN}, {"text": "o", "color": VIOLET}, {"text": "N", "color": CYAN}]}
o = json.load(open(OP, encoding="utf-8"))
old = json.dumps(o.get("name"), ensure_ascii=True)
o["name"] = NAME
json.dump(o, open(OP, "w", encoding="utf-8", newline="\n"), indent=2, ensure_ascii=False)
print("list applied: origin name", "unchanged" if old == json.dumps(NAME, ensure_ascii=True) else "rewritten (was " + old[:60] + "...)")
