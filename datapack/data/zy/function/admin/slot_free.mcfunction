#> zy:admin/slot_free
#
# Libère la place d'un joueur absent : /function zy:admin/slot_free {name:"Pseudo"}.
#
# Appelée par : zy:admin/help
# Scores :
#   zy.slot    multijoueur : 1 si ce joueur occupe une place ZyoN. #held compte les places prises, le nombre de places est réglé sur #slots dans zy.cfg.

# op : /function zy:admin/slot_free {name:"Player"}  libère la place d'un joueur absent
$execute unless score $(name) zy.slot matches 1 run return run tellraw @s ["", {"translate": "zy.mp.admin.not_holder", "fallback": "%s does not hold a ZyoN place.", "color": "red", "with": ["$(name)"]}]
$execute if entity @a[name=$(name),tag=zy.z] run return run tellraw @s ["", {"translate": "zy.mp.admin.online", "fallback": "%s is online: use /origin revoke %s origins:origin to take the origin away (this frees the place).", "color": "gold", "with": ["$(name)", "$(name)"]}]
$scoreboard players set $(name) zy.slot 0
scoreboard players remove #held zy.slot 1
execute if score #held zy.slot matches ..-1 run scoreboard players set #held zy.slot 0
$data remove storage zy:slots names[{n:"$(name)"}]
$tellraw @s ["", {"translate": "zy.mp.admin.freed", "fallback": "Place freed: %s", "color": "green", "with": ["$(name)"]}]
