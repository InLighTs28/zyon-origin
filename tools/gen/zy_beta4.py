# ZyoN — beta.4 (run AFTER zy_plate.py, before zy_check.py; re-runnable on the instance packs).
# Needs Origins 1.55.0+ / Apoli 1.147.0+:
#  * Perception · Erase: apoli:mobs_ignore in zy:erased (mobs that are not erased themselves leave the bearer alone);
#    the vanilla Invisibility effect on erased mobs is gone (apoli:invisibility already hides them).
#  * Perception · Reveal sealed on yourself: zy:true_sight (apoli:see_invisible), you see invisible beings see-through.
#  * Menus (apoli:gui): zy:menu (controls / HUD / live network card), opened by /trigger zy.cfg set 2|3|5;
#    zy:pact, an ACCEPT / REFUSE window granted to a player a ZyoN asks (the chat buttons stay as a fallback).
import json, os, re
INST = r"C:\Users\chris\curseforge\minecraft\Instances\Zyon Origin [1.21.1]"
D = os.path.join(INST, "datapacks", "ZyoN", "data", "zy"); F = os.path.join(D, "function"); P = os.path.join(D, "powers")
LANG = os.path.join(INST, "resourcepacks", "ZyoN-RP", "assets", "zy", "lang")
def rd(p): return open(os.path.join(F, p), encoding="utf-8").read()
def wr(p, s): os.makedirs(os.path.dirname(os.path.join(F, p)), exist_ok=True); open(os.path.join(F, p), "w", encoding="utf-8", newline="\n").write(s)
def W(p, lines): wr(p, "\n".join(lines) + "\n")
def lines(p): return rd(p).rstrip("\n").split("\n")
def jl(p): return json.load(open(p, encoding="utf-8"))
def jd(p, o): os.makedirs(os.path.dirname(p), exist_ok=True); json.dump(o, open(p, "w", encoding="utf-8", newline="\n"), indent=2, ensure_ascii=False)
EN, FR = {}, {}
def L(k, e, f): EN[k] = e; FR[k] = f
def T(k, color=None, **kw):   # translated text component with its English fallback
    o = {"translate": k, "fallback": EN.get(k) or jl(os.path.join(LANG, "en_us.json"))[k]}
    if color: o["color"] = color
    o.update(kw); return o
def cmd(c): return {"type": "apoli:execute_command", "command": c}
def seq(*a): return {"type": "apoli:and", "actions": list(a)}
def score(obj, cmp, v): return {"type": "apoli:scoreboard", "objective": obj, "comparison": cmp, "compare_to": v}

# ================================================================== objectives
lp = os.path.join(F, "load.mcfunction"); s = open(lp, encoding="utf-8").read()
if "add zy.mpage dummy" not in s:
    s = s.replace("scoreboard objectives add zy.cfg trigger", "scoreboard objectives add zy.cfg trigger\nscoreboard objectives add zy.mpage dummy", 1)
open(lp, "w", encoding="utf-8", newline="\n").write(s)

# ================================================================== Perception · Erase: mobs ignore the bearer
ep = os.path.join(P, "erased.json"); e = jl(ep)
e["unseen"] = {"type": "apoli:mobs_ignore", "provokable": False,
               "mob_condition": {"type": "apoli:power", "power": "zy:erased", "inverted": True}}
jd(ep, e)
W("type/perception/erase.mcfunction",
  ["# erased beings: mobs ignore them (power zy:erased, apoli:mobs_ignore) and apoli:invisibility hides them",
   "# erased beings cannot rush: mobs slowed, players lose sprint (power zy:erased)"] +
  [l for l in lines("type/perception/erase.mcfunction")
   if not l.startswith("#") and "minecraft:invisibility 2 0 true" not in l])

# ================================================================== Perception · Reveal on yourself: true sight
jd(os.path.join(P, "true_sight.json"), {
    "type": "apoli:see_invisible", "hidden": True, "source": "effect", "opacity": 0.45,
    "condition": {"type": "apoli:and", "conditions": [
        {"type": "apoli:has_command_tag", "command_tag": "zy.s8"}, score("zy.o5", ">=", 1)]},
    "bientity_condition": {"type": "apoli:distance", "comparison": "<=", "compare_to": 32}})

# ================================================================== texts
L("zy.menu.title", "ZYON · NETWORK CONSOLE", "ZYON · CONSOLE DU RÉSEAU")
L("zy.menu.tab.keys", "Controls", "Commandes")
L("zy.menu.tab.hud", "HUD", "HUD")
L("zy.menu.tab.net", "Network", "Réseau")
L("zy.menu.hud_toggle", "HUD on / off", "HUD oui / non")
L("zy.menu.close", "Close", "Fermer")
L("zy.cfg.k6", "▸ 3rd key: tap = Siphon ⇄ last seal · hold = network card (read only)",
  "▸ 3e touche : appui = Siphon ⇄ dernier sceau · maintien = fiche du réseau (lecture seule)")
L("zy.cfg.k10", "▸ Link Emitter in the main hand: aim at a bearer, sneak + wheel = dose, right-click = next gauge / seal",
  "▸ Émetteur en main principale : vise un porteur, accroupi + molette = dosage, clic droit = jauge / sceau suivant")
L("zy.cfg.k11", "▸ This console: /trigger zy.cfg set 2 (controls), 3 (HUD), 5 (network)",
  "▸ Cette console : /trigger zy.cfg set 2 (commandes), 3 (HUD), 5 (réseau)")
L("zy.menu.net.title", "━━ YOUR NETWORK, LIVE ━━", "━━ TON RÉSEAU, EN DIRECT ━━")
L("zy.menu.net.flux", "Flux", "Flux")
L("zy.menu.net.sync", "Sync", "Synchro")
L("zy.menu.net.res", "Resonance", "Résonance")
L("zy.menu.net.tier", "tier", "palier")
L("zy.menu.net.seals", "Seals used", "Sceaux utilisés")
L("zy.menu.net.siph", "Siphons", "Siphons")
L("zy.menu.net.hint", "Tune each link with the Link Emitter in your main hand. Sync ≥ 75 % overclocks the network, 0 % makes it drift. Flux ≤ 3/10: eat or siphon now.",
  "Règle chaque lien avec l'Émetteur en main principale. Synchro ≥ 75 % : le réseau s'emballe ; 0 % : il dérive. Flux ≤ 3/10 : mange ou siphonne tout de suite.")
L("zy.pact.gui_title", "NETWORK PACT", "PACTE DE RÉSEAU")
L("zy.pact.gui_body", "A ZyoN wants to link you to their network: shared wounds and effects, pull, stats. You can break the pact at any time from the chat.",
  "Un ZyoN veut te lier à son réseau : blessures et effets partagés, attraction, stats. Tu pourras rompre le pacte à tout moment depuis le chat.")
L("zy.pact.gui_accept", "Accept", "Accepter")
L("zy.pact.gui_refuse", "Refuse", "Refuser")

# ================================================================== zy:menu (controls / HUD / network)
def page(n): return score("zy.mpage", "==", n)
NL = "\n"
keys = [T("zy.cfg.keys_title", "aqua", bold=True)] + [T(k, "gray") for k in
        ("zy.cfg.k1", "zy.cfg.k1b", "zy.cfg.k2", "zy.cfg.k3", "zy.cfg.k4", "zy.cfg.k5", "zy.cfg.k6", "zy.cfg.k10", "zy.cfg.k7", "zy.cfg.k9", "zy.cfg.k11")]
def joined(parts):
    out = [""]
    for i, p_ in enumerate(parts):
        if i: out.append(NL)
        out.append(p_)
    return out
# HUD page: the same lines (and icon glyphs) as the chat guide
g = rd("cfg/hud_guide.mcfunction"); guide = json.loads(g[g.index("["):])
guide = [x for x in guide if x != ""]
while guide and guide[0] == "\n": guide.pop(0)
NET = ["", T("zy.menu.net.title", "aqua", bold=True), NL,
       T("zy.menu.net.flux", "#ffc040"), {"text": " $(resource(zy:hud/flux)) / 10", "color": "white"}, "   ",
       T("zy.menu.net.sync", "#5ae6ff"), {"text": " $(resource(zy:hud/sync) * 10) %", "color": "white"}, NL,
       T("zy.menu.net.res", "#a569f0"), {"text": " $(resource(zy:hud/res) * 10) %", "color": "white"}, "   ",
       T("zy.menu.net.tier", "gray"), {"text": " $(resource(zy:hud/tier)) / 7", "color": "white"}, NL,
       T("zy.menu.net.seals", "#60dc60"), {"text": " $(resource(zy:hud/used)) / $(resource(zy:hud/cap))", "color": "white"}, "   ",
       T("zy.menu.net.siph", "#ff5a5a"), {"text": " $(resource(zy:hud/siph))", "color": "white"}, NL, NL,
       T("zy.menu.net.hint", "dark_aqua")]
W_, H_ = 320, 214
def tab(label, n, x):
    return {"type": "apoli:button", "text": T(label), "x": x, "y": 6, "width": 70, "height": 18,
            "text_color": "#A0E8FF", "hover_text_color": "#FFFFFF", "press_condition": score("zy.mpage", "!=", n),
            "action_on_press": seq(cmd(f"scoreboard players set @s zy.mpage {n}"), cmd("playsound zy:ui.blip player @s ~ ~ ~ 0.5 1.4"))}
def body(text, n, scale=0.85):
    return {"type": "apoli:text", "text": text, "x": 10, "y": 30, "width": W_ - 20, "scale": scale, "condition": page(n)}
menu = {
    "type": "apoli:gui", "hidden": True, "id": "zy:menu", "open_with_key": False, "show_inventory": False,
    "show_vanilla_background": True, "memory": False, "width": W_, "height": H_,
    "elements": [
        tab("zy.menu.tab.keys", 1, 8), tab("zy.menu.tab.hud", 2, 82), tab("zy.menu.tab.net", 3, 156),
        {"type": "apoli:button", "text": T("zy.menu.close"), "x": 236, "y": 6, "width": 76, "height": 18,
         "text_color": "#FFC040", "action_on_press": {"type": "apoli:close_gui", "gui": "zy:menu"}},
        body(joined(keys), 1), body(["", *guide], 2), body(NET, 3, 0.95),
        {"type": "apoli:button", "text": T("zy.menu.hud_toggle"), "anchor": "bottom_right", "x": -8, "y": -6, "width": 96, "height": 16,
         "condition": {"type": "apoli:scoreboard", "objective": "zy.mpage", "comparison": ">=", "compare_to": 2},
         "action_on_press": cmd("function zy:cfg/hud_cycle")}]}
jd(os.path.join(P, "menu.json"), menu)
jd(os.path.join(P, "ui", "open_menu.json"), {"type": "apoli:action_on_callback", "hidden": True,
    "entity_action_gained": {"type": "apoli:open_gui", "power": "zy:menu"}})
W("menu/open.mcfunction", ["# as a ZyoN player, with zy.mpage set: open the console (zy:ui/open_menu opens it when granted)",
                           "power revoke @s zy:ui/open_menu", "power grant @s zy:ui/open_menu",
                           "playsound zy:ui.open player @s ~ ~ ~ 0.6 1.2"])
run = [l for l in lines("cfg/run.mcfunction")
       if not re.match(r"execute if score @s zy\.cfg matches [235] run ", l) and "zy:menu/open" not in l and "zy.mpage" not in l]
i = run.index("scoreboard players set @s zy.cfg 0")
run[i:i] = ["execute if score @s zy.cfg matches 2 run scoreboard players set @s zy.mpage 1",
            "execute if score @s zy.cfg matches 3 run scoreboard players set @s zy.mpage 2",
            "execute if score @s zy.cfg matches 5 run scoreboard players set @s zy.mpage 3",
            "execute if score @s zy.cfg matches 2..5 unless score @s zy.cfg matches 4 run function zy:menu/open"]
W("cfg/run.mcfunction", run)

# ================================================================== zy:pact (ACCEPT / REFUSE window for the asked player)
close = {"type": "apoli:close_gui", "gui": "zy:pact_menu"}
pact = {"type": "apoli:multiple", "hidden": True,
        "menu": {"type": "apoli:gui", "id": "zy:pact_menu", "open_with_key": False, "show_inventory": False,
                 "show_vanilla_background": True, "memory": False, "width": 220, "height": 96,
                 "elements": [
                     {"type": "apoli:text", "text": T("zy.pact.gui_title", "#5ae6ff", bold=True), "anchor": "top", "y": 8, "centered": True, "width": 200},
                     {"type": "apoli:text", "text": T("zy.pact.gui_body", "gray"), "x": 10, "y": 22, "width": 200},
                     {"type": "apoli:button", "text": T("zy.pact.gui_accept"), "anchor": "bottom", "x": -50, "y": -8, "width": 84,
                      "text_color": "#60DC60", "hover_text_color": "#FFFFFF",
                      "action_on_press": seq(cmd("scoreboard players operation @s zy.ok = @s zy.req"), close)},
                     {"type": "apoli:button", "text": T("zy.pact.gui_refuse"), "anchor": "bottom", "x": 50, "y": -8, "width": 84,
                      "text_color": "#FF5A5A", "hover_text_color": "#FFFFFF",
                      "action_on_press": seq(cmd("scoreboard players set @s zy.ok -2"), close)}]},
        "open": {"type": "apoli:action_on_callback", "entity_action_gained": {"type": "apoli:open_gui", "power": "zy:pact_menu"}}}
jd(os.path.join(P, "pact.json"), pact)
at = [l for l in lines("pact/ask_target.mcfunction") if "zy:pact" not in l or "function" in l]
at += ["power revoke @s zy:pact", "power grant @s zy:pact"]
W("pact/ask_target.mcfunction", at)
for f in ("pact/accept.mcfunction", "pact/neg.mcfunction"):
    W(f, ["power revoke @s zy:pact"] + [l for l in lines(f) if l != "power revoke @s zy:pact"])

# ================================================================== origin power list
op = os.path.join(D, "origins", "zyon.json"); o = jl(op)
for x in ("zy:true_sight", "zy:menu", "zy:ui/open_menu"):
    if x not in o["powers"]: o["powers"].append(x)
jd(op, o)

# ================================================================== lang
for fn, src in (("en_us.json", EN), ("fr_fr.json", FR)):
    p = os.path.join(LANG, fn); d_ = jl(p); d_.update(src); jd(p, d_)
EN_ALL = jl(os.path.join(LANG, "en_us.json"))
def sync(o_):
    if isinstance(o_, dict):
        if "translate" in o_ and o_["translate"] in EN_ALL and "fallback" in o_: o_["fallback"] = EN_ALL[o_["translate"]]
        for v in o_.values(): sync(v)
    elif isinstance(o_, list):
        for v in o_: sync(v)
for root, _, files in os.walk(D):
    for f in files:
        if f.endswith(".json"):
            p = os.path.join(root, f); o_ = jl(p); before = json.dumps(o_); sync(o_)
            if json.dumps(o_) != before: jd(p, o_)
# chat help: same k6 fix in the tellraw fallback
h = rd("cfg/help.mcfunction")
h = re.sub(r'("translate": "zy\.cfg\.k6", "fallback": ")[^"]*(")', lambda m: m.group(1) + EN["zy.cfg.k6"] + m.group(2), h)
wr("cfg/help.mcfunction", h)
print("beta.4 applied")
