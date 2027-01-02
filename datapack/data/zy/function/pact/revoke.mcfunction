#> zy:pact/revoke
#
# Le joueur rompt le pacte : son sceau tombe (en PvP il reste, avec un avertissement).
#
# Appelée par : zy:pact/neg
# Scores : zy.trust, zy.pkm, zy.req, zy.cfg, zy.owner, zy.id, zy.lbo, zy.lbl (définitions dans
# docs/GLOSSAIRE.md)

scoreboard players reset @s zy.trust
scoreboard players reset @s zy.pkm
scoreboard players reset @s zy.req
execute if score #pvp zy.cfg matches 1 if entity @s[tag=zy.m] unless score @s zy.owner = @s zy.id run tellraw @s ["", {"text": "◆ ", "color": "#ffc040"}, {"translate": "zy.pact.pvp", "fallback": "PvP mode: the seal holds until it fades.", "color": "gray"}]
execute unless score #pvp zy.cfg matches 1 if entity @s[tag=zy.m] unless score @s zy.owner = @s zy.id at @s run function zy:seal/self_release
tellraw @s ["", {"text": "◆ ", "color": "#a569f0"}, {"translate": "zy.pact.revoked", "fallback": "Pact broken: no ZyoN can seal you without asking again.", "color": "gray"}]
scoreboard players reset @s zy.lbo
scoreboard players reset @s zy.lbl
