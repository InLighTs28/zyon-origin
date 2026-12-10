#> zy:debug/info
#
# Affiche l'état du réseau dans le chat.
#
# Appelée par : zy:debug/help
# Scores : zy.dbg, zy.tier, zy.res, zy.count, zy.cap, zy.siphons, zy.range, zy.rate, zy.ndorm, zy.food,
# zy.pulsecd, zy.lock (définitions dans docs/GLOSSAIRE.md)

function zy:debug/guard
function zy:core/begin
function zy:core/count
function zy:core/end
tellraw @s ["", {"text": "\n"}, {"translate": "zy.dbg.info", "fallback": "━━ ZYON · STATUS ━━", "color": "aqua", "bold": true}, "\n ", {"translate": "zy.dbg.row.tier", "fallback": "Tier ", "color": "gray"}, {"score": {"name": "@s", "objective": "zy.tier"}, "color": "light_purple"}, "  ", {"translate": "zy.dbg.row.res", "fallback": "Resonance ", "color": "gray"}, {"score": {"name": "@s", "objective": "zy.res"}, "color": "white"}, "\n ", {"translate": "zy.dbg.row.count", "fallback": "Seals ", "color": "gray"}, {"score": {"name": "@s", "objective": "zy.count"}, "color": "aqua"}, "/", {"score": {"name": "@s", "objective": "zy.cap"}, "color": "aqua"}, "  ", {"translate": "zy.dbg.row.siph", "fallback": "Siphons ", "color": "gray"}, {"score": {"name": "@s", "objective": "zy.siphons"}, "color": "dark_purple"}, "/2  ", {"translate": "zy.dbg.row.range", "fallback": "Range ", "color": "gray"}, {"score": {"name": "@s", "objective": "zy.range"}, "color": "white"}, "\n ", {"translate": "zy.dbg.row.rate", "fallback": "Transfer % ", "color": "gray"}, {"score": {"name": "@s", "objective": "zy.rate"}, "color": "white"}, "  ", {"translate": "zy.dbg.row.dorm", "fallback": "Dormant ", "color": "gray"}, {"score": {"name": "@s", "objective": "zy.ndorm"}, "color": "gold"}, "  ", {"translate": "zy.dbg.row.food", "fallback": "Flux ", "color": "gray"}, {"score": {"name": "@s", "objective": "zy.food"}, "color": "aqua"}, "\n ", {"translate": "zy.dbg.row.pcd", "fallback": "Pulse cd ", "color": "gray"}, {"score": {"name": "@s", "objective": "zy.pulsecd"}, "color": "white"}, "  ", {"translate": "zy.dbg.row.lock", "fallback": "Oath lock ", "color": "gray"}, {"score": {"name": "@s", "objective": "zy.lock"}, "color": "red"}]
