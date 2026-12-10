# ZyoN — documentation pédagogique du datapack (DERNIER générateur, juste avant zy_check.py ; relançable).
#
# Pourquoi ce générateur existe : les autres générateurs (zy_tuner … zy_aim) patchent les fichiers du pack
# et en réécrivent une partie à chaque passage. Un commentaire ajouté à la main serait donc effacé. Celui-ci
# passe en dernier et ajoute, sans changer une seule commande :
#   1. un en-tête en français en haut de chaque .mcfunction (rôle, qui l'appelle, scores utilisés) ;
#   2. la traduction française des commentaires d'origine (écrits en anglais par les générateurs) ;
#   3. des notes ancrées au-dessus de lignes précises (le « pourquoi » d'une astuce) ;
#   4. la définition de chaque score juste au-dessus de sa création dans load.mcfunction ;
#   5. les pages docs/GLOSSAIRE.md, docs/FONCTIONS.md et docs/FICHIERS_JSON.md, recalculées à chaque passage ;
#   6. le ménage des fichiers morts (doublons que plus rien n'utilise), après vérification.
# Les textes eux-mêmes sont dans zy_doc_fr.py : c'est là qu'on corrige ou complète une explication.
#
# Chaîne complète :
#   zy_doc --retirer → zy_tuner → zy_events → zy_sigils → zy_redesign → zy_plate → zy_beta4 → zy_multi
#   → zy_prints → zy_aim → zy_list → zy_doc → zy_check
# « --retirer » remet les fichiers exactement dans l'état où les générateurs les ont écrits (en-têtes, notes
# et traductions enlevés) : leurs ancres de texte retrouvent donc ce qu'elles attendent.
#
# Usage :
#   python zy_doc.py                 documente le pack de l'instance
#   python zy_doc.py --retirer       enlève toute la documentation (à lancer avant le reste de la chaîne)
#   python zy_doc.py --verifier      ne modifie rien, affiche seulement le bilan (textes manquants, etc.)
#   python zy_doc.py --pack <dossier du datapack> [--docs <dossier docs>]   travaille sur un autre dossier
import json, os, re, sys, textwrap, collections

SP = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SP)
import zy_doc_fr as FR

INST = r"C:\Users\chris\curseforge\minecraft\Instances\Zyon Origin [1.21.1]"
args = sys.argv[1:]
def opt(name, default):
    return args[args.index(name) + 1] if name in args else default
PACK = opt("--pack", os.path.join(INST, "datapacks", "ZyoN"))
LANG = opt("--lang", os.path.join(INST, "resourcepacks", "ZyoN-RP", "assets", "zy", "lang", "fr_fr.json"))
DOCS = opt("--docs", os.path.normpath(os.path.join(SP, "..", "..", "docs")))
RETIRER = "--retirer" in args
VERIFIER = "--verifier" in args

DATA = os.path.join(PACK, "data")
F = os.path.join(DATA, "zy", "function")
LARGEUR = 110                       # largeur des commentaires ajoutés
TITRE = "#> "                       # première ligne d'un en-tête : « #> zy:dossier/nom »


def rd(p): return open(p, encoding="utf-8").read()
def wr(p, s): open(p, "w", encoding="utf-8", newline="\n").write(s)
def rel(p): return os.path.relpath(p, DATA).replace(os.sep, "/")


# ------------------------------------------------------------------ inventaire des fonctions
FONCS = {}                          # "zy:core/tick" -> chemin du fichier
for d, _, fs in os.walk(F):
    for f in fs:
        if f.endswith(".mcfunction"):
            p = os.path.join(d, f)
            FONCS["zy:" + os.path.relpath(p, F).replace(os.sep, "/")[:-11]] = p

# traductions et notes, dans les deux sens (les lignes sont comparées entières, espaces compris)
TRAD = {"# " + en: "# " + fr for en, fr in FR.TRAD.items()}
INV = {v: k for k, v in TRAD.items()}
assert len(INV) == len(TRAD), "deux commentaires anglais ont la même traduction : --retirer ne saurait pas lequel remettre"
def commentaire(texte, indent="# "):
    """Coupe un texte en lignes de commentaire (une ligne « # » seule sépare deux paragraphes)."""
    out = []
    for par in texte.split("\n"):
        out += [indent + l for l in (textwrap.wrap(par, LARGEUR - len(indent)) or [""])]
    return [l.rstrip() for l in out]


NOTES_TXT = {l for notes in FR.NOTES.values() for _, texte in notes for l in commentaire(texte) if l != "#"}
for notes in FR.NOTES.values():
    for _, texte in notes: assert "\n" not in texte, "une note ancrée tient en un seul paragraphe"
SCORE_TXT = {f"# {o} : {t}" for o, t in FR.SCORES.items()}
CONST_TXT = {"# " + t for t in FR.CONSTANTES.values()}


def retirer(s):
    """Rend le texte exact écrit par les générateurs : sans en-tête, sans notes, commentaires d'origine."""
    ls = s.split("\n")
    if ls and ls[0].startswith(TITRE):              # l'en-tête va jusqu'à la première ligne vide comprise
        k = ls.index("") if "" in ls else len(ls)
        ls = ls[k + 1:]
    out = []
    for l in ls:
        if l in NOTES_TXT or l in SCORE_TXT or l in CONST_TXT:
            continue
        out.append(INV.get(l, l))
    return "\n".join(out)


# ------------------------------------------------------------------ mode --retirer
if RETIRER:
    n = 0
    for f, p in FONCS.items():
        s = rd(p); t = retirer(s)
        if t != s: wr(p, t); n += 1
    print("documentation retirée de", n, "fonctions")
    sys.exit(0)


# ------------------------------------------------------------------ graphe des appels (qui appelle qui)
APPELANTS = collections.defaultdict(set)
RE_APPEL = re.compile(r"function (#?[a-z0-9_]+:[a-z0-9_/]+)")
for d, _, fs in os.walk(DATA):
    for f in fs:
        p = os.path.join(d, f)
        if not f.endswith((".mcfunction", ".json")): continue
        s = rd(p)
        if f.endswith(".mcfunction"):
            s = retirer(s)
            src = "zy:" + os.path.relpath(p, F).replace(os.sep, "/")[:-11] if p.startswith(F) else rel(p)
        else:
            src = rel(p)
        for cible in RE_APPEL.findall(s):
            if cible != src: APPELANTS[cible].add(src)
        if "/tags/function/" in rel(p):                  # #minecraft:tick, #minecraft:load
            nom = "#" + rel(p).split("/")[0] + ":" + os.path.basename(p)[:-5]
            for v in json.loads(s)["values"]:
                APPELANTS[v if isinstance(v, str) else v["id"]].add(nom)

# scores réellement créés dans load.mcfunction
CREES = re.findall(r"objectives add (zy\.[a-z0-9]+)", retirer(rd(FONCS["zy:load"])))


# textes des notifications : numéro zy.note -> texte français (lu dans powers/hud/text.json + fr_fr.json)
NOTIF = {}
try:
    _fr = json.loads(rd(LANG))
    _tj = json.loads(rd(os.path.join(DATA, "zy", "powers", "hud", "text.json")))
    _barre = [a for a in _tj["entity_action"]["actions"] if a.get("bar") == "top_center"][0]
    for _e in _barre["text"]:
        _n = re.search(r'"objective": "zy\.note", "comparison": "==", "compare_to": (\d+)', json.dumps(_e.get("condition", {})))
        if _n:
            _t = " ".join(_fr.get(k, "") for k in re.findall(r'"translate": "([^"]+)"', json.dumps(_e["text"]))).strip()
            if _t: NOTIF.setdefault(int(_n.group(1)), _t)
except (OSError, KeyError, IndexError, ValueError) as _err:
    print("textes des notifications indisponibles :", _err)


def description(chemin):
    """Texte du rôle d'une fonction : entrée exacte, sinon premier motif qui correspond, sinon None."""
    if chemin in FR.FONCTIONS: return FR.FONCTIONS[chemin]
    for motif, gabarit in FR.MOTIFS:
        m = re.fullmatch(motif, chemin)
        if m: return gabarit.format(*m.groups(), **m.groupdict())
    return None


def appelants_lisibles(f):
    a = sorted(APPELANTS.get(f, ()))
    if not a: return None
    a = [x.replace("zy/powers/", "pouvoir ").replace("zy/advancement/", "progrès ").replace(".json", "") for x in a]
    if len(a) > 6: a = a[:6] + [f"et {len(a) - 6} autres"]
    return ", ".join(a)


def scores_utilises(code):
    vus = []
    for o in re.findall(r"\b(zy\.[a-z0-9]+)\b", code):
        if o in FR.SCORES and o not in vus and o != "zy.tmp" and o in CREES: vus.append(o)
    return vus


def entete(f, code):
    chemin = f[3:]
    d = description(chemin)
    ls = [TITRE + f, "#"]
    ls += commentaire(d) if d else ["# (rôle à décrire dans tools/gen/zy_doc_fr.py)"]
    ctx = FR.CONTEXTE.get(chemin)
    if ctx: ls += ["#"] + commentaire("Exécutée " + ctx)
    for n in sorted({int(x) for x in re.findall(r"zy\.note (\d+)\b", code)}):
        if n in NOTIF: ls += commentaire(f"Notification n° {n} : « {NOTIF[n]} »")
    a = appelants_lisibles(f)
    ls += ["#", "# Appelée par : " + a if a else "# Appelée par : aucune autre fonction (commande à taper, ou fonction orpheline)"]
    sc = [] if f == "zy:load" else scores_utilises(code)  # load : chaque score est déjà expliqué sur sa ligne
    if sc:
        if len(sc) <= 6:
            ls += ["# Scores :"] + [f"#   {o:<10} {FR.SCORES[o]}" for o in sc]
        else:
            reste = f" et {len(sc) - 12} autres" if len(sc) > 12 else ""
            ls += commentaire("Scores : " + ", ".join(sc[:12]) + reste + " (définitions dans docs/GLOSSAIRE.md)")
    return [l.rstrip() for l in ls] + [""]


def documenter(f, brut):
    """brut = texte des générateurs ; renvoie le texte documenté."""
    chemin = f[3:]
    ls = brut.split("\n")
    out = []
    notes = FR.NOTES.get(chemin, [])
    poses = set()
    for l in ls:
        for i, (ancre, texte) in enumerate(notes):
            if i not in poses and l.startswith(ancre):
                out += commentaire(texte); poses.add(i)
        if f == "zy:load":
            m = re.match(r"scoreboard objectives add (zy\.[a-z0-9]+) ", l)
            if m and m.group(1) in FR.SCORES: out.append(f"# {m.group(1)} : {FR.SCORES[m.group(1)]}")
            m = re.match(r"scoreboard players set (#\w+) zy\.tmp ", l)
            if m and m.group(1) in FR.CONSTANTES and "# " + FR.CONSTANTES[m.group(1)] not in out:
                out.append("# " + FR.CONSTANTES[m.group(1)])
        out.append(TRAD.get(l, l))
    manquees = [a for i, (a, _) in enumerate(notes) if i not in poses]
    return "\n".join(entete(f, brut) + out), manquees


# ------------------------------------------------------------------ passage sur toutes les fonctions
bilan = collections.Counter(); sans_desc = []; notes_perdues = []; non_traduits = collections.Counter()
for f, p in sorted(FONCS.items()):
    s = rd(p)
    brut = retirer(s)
    doc, manquees = documenter(f, brut)
    if description(f[3:]) is None: sans_desc.append(f)
    notes_perdues += [(f, a) for a in manquees]
    for l in brut.split("\n"):
        if l.startswith("#") and l not in TRAD and "zy_" not in l: non_traduits[l] += 1
    # contrôle : seules des lignes de commentaire ou vides ont changé
    cmd = lambda t: [l for l in t.split("\n") if l.strip() and not l.lstrip().startswith("#")]
    assert cmd(doc) == cmd(brut), f
    assert retirer(doc) == brut, ("aller-retour impossible", f)
    if doc != s:
        bilan["modifiées"] += 1
        if not VERIFIER: wr(p, doc)

# ------------------------------------------------------------------ ménage : fichiers que plus rien n'utilise
tout = "\n".join(rd(os.path.join(d, x)) for d, _, fs in os.walk(DATA) for x in fs if x.endswith((".json", ".mcfunction")))
for r, ref in FR.FICHIERS_MORTS.items():
    p = os.path.join(DATA, *r.split("/"))
    if not os.path.exists(p): continue
    if ref in tout.replace(rd(p), ""):
        print("GARDÉ (encore utilisé)", r); continue
    bilan["fichiers morts supprimés"] += 1
    if not VERIFIER: os.remove(p)


# ------------------------------------------------------------------ pages de docs/ (recalculées)
def page_glossaire():
    ls = ["# Glossaire des scores, tags et stockages de ZyoN", "",
          "*Page générée par `tools/gen/zy_doc.py` à partir de `tools/gen/zy_doc_fr.py` : corrige les textes là-bas.*", "",
          FR.INTRO_GLOSSAIRE, "", "## Scores (objectifs du scoreboard)", "",
          "| Score | Critère | Rôle |", "|---|---|---|"]
    load = retirer(rd(FONCS["zy:load"]))
    for o, crit in re.findall(r"objectives add (zy\.[a-z0-9]+) (\S+)", load):
        ls.append(f"| `{o}` | {crit} | {FR.SCORES.get(o, '*à décrire*')} |")
    ls += ["", "## Constantes (joueurs factices de `zy.tmp`)", "", FR.INTRO_CONSTANTES, "",
           "| Nom | Rôle |", "|---|---|"] + [f"| `{k}` | {v} |" for k, v in FR.CONSTANTES.items()]
    ls += ["", "## Tags d'entité", "", "| Tag | Porté par | Rôle |", "|---|---|---|"]
    ls += [f"| `{t}` | {q} | {r} |" for t, (q, r) in FR.TAGS.items()]
    ls += ["", "## Stockages (`data storage`)", "", "| Stockage | Rôle |", "|---|---|"]
    ls += [f"| `{t}` | {r} |" for t, r in FR.STOCKAGES.items()]
    return "\n".join(ls) + "\n"


def page_fonctions():
    ls = ["# Toutes les fonctions de ZyoN, dossier par dossier", "",
          "*Page générée par `tools/gen/zy_doc.py` : la même description est en tête de chaque fichier.*", ""]
    par_dossier = collections.defaultdict(list)
    for f in sorted(FONCS):
        par_dossier[f[3:].split("/")[0] if "/" in f[3:] else "(racine)"].append(f)
    for dos in sorted(par_dossier, key=lambda x: (x != "(racine)", x)):
        ls += [f"## `{dos}/`" if dos != "(racine)" else "## Racine", ""]
        if dos in FR.DOSSIERS: ls += [FR.DOSSIERS[dos], ""]
        ls += ["| Fonction | Rôle | Appelée par |", "|---|---|---|"]
        for f in par_dossier[dos]:
            d = (description(f[3:]) or "*à décrire*").replace("\n", " ").replace("|", "\\|")
            a = (appelants_lisibles(f) or "—").replace("|", "\\|")
            ls.append(f"| `{f}` | {d} | {a} |")
        ls.append("")
    return "\n".join(ls)


def page_json():
    ls = ["# Les fichiers JSON de ZyoN", "",
          "*Page générée par `tools/gen/zy_doc.py`. Le JSON n'accepte pas de commentaires : leurs explications sont ici.*", "",
          FR.INTRO_JSON, ""]
    par_dossier = collections.defaultdict(list)
    for d, _, fs in os.walk(DATA):
        for x in sorted(fs):
            if x.endswith(".json"): par_dossier[os.path.dirname(rel(os.path.join(d, x)))].append(rel(os.path.join(d, x)))
    for dos in sorted(par_dossier):
        ls += [f"## `{dos}/`", ""]
        if dos in FR.DOSSIERS_JSON: ls += [FR.DOSSIERS_JSON[dos], ""]
        ls += ["| Fichier | Type | Taille | Rôle |", "|---|---|---|---|"]
        for r in par_dossier[dos]:
            p = os.path.join(DATA, *r.split("/"))
            try: o = json.loads(rd(p))
            except Exception: o = {}
            typ = o.get("type", "") if isinstance(o, dict) else ""
            if isinstance(o, dict) and not typ and "criteria" in o: typ = "progrès"
            desc = FR.JSONS.get(r) or next((g.format(*m.groups()) for mo, g in FR.MOTIFS_JSON
                                           for m in [re.fullmatch(mo, r)] if m), "*à décrire*")
            ko = os.path.getsize(p) / 1024
            ls.append(f"| `{os.path.basename(r)}` | {('`' + typ + '`') if typ else ''} | {ko:.1f} Ko | {desc} |")
        ls.append("")
    return "\n".join(ls)


if not VERIFIER and os.path.isdir(DOCS):
    for nom, contenu in (("GLOSSAIRE.md", page_glossaire()), ("FONCTIONS.md", page_fonctions()), ("FICHIERS_JSON.md", page_json())):
        wr(os.path.join(DOCS, nom), contenu)

# ------------------------------------------------------------------ bilan
scores_sans = [o for o in CREES if o not in FR.SCORES]
print("fonctions :", len(FONCS), "| modifiées :", bilan["modifiées"], "| sans description :", len(sans_desc),
      "| scores sans définition :", len(scores_sans), "| commentaires non traduits :", len(non_traduits),
      "| notes sans ancre :", len(notes_perdues), "| fichiers morts supprimés :", bilan["fichiers morts supprimés"])
for f in sans_desc[:15]: print("  à décrire :", f)
for o in scores_sans[:15]: print("  score à définir :", o)
for l in list(non_traduits)[:15]: print("  à traduire :", l)
for f, a in notes_perdues: print("  ancre introuvable :", f, "->", a[:60])
