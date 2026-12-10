#> zy:multi/bond/sworn
#
# Lien durable accepté : le joueur garde une part de Résonance en bonus passif.
#
# Appelée par : zy:pact/accept
# Scores :
#   zy.lbo     lien durable : zy.pid du ZyoN auquel ce joueur est lié.
#   zy.pid     identifiant permanent du pacte : il ne change pas à la mort, contrairement à zy.id.

tellraw @s ["", {"translate": "zy.mp.bond.sworn", "fallback": "◆ Lasting bond sealed: stay linked to share its Resonance (Luck, then Haste, then Hero of the Village).", "color": "#a569f0"}]
tag @s add zy.bme
scoreboard players operation #bp zy.tmp = @s zy.lbo
execute as @a[tag=zy.z] if score @s zy.pid = #bp zy.tmp run tellraw @s ["", {"text": "◆ ", "color": "#a569f0"}, {"selector": "@a[tag=zy.bme,limit=1]", "color": "white"}, {"translate": "zy.mp.bond.told", "fallback": " is now your lasting bearer: your Anchor reaches them twice as far.", "color": "gray"}]
tag @s remove zy.bme
