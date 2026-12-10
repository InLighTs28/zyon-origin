#> zy:multi/bond/level
#
# Le lien durable monte de niveau : message et son.
#
# Appelée par : zy:multi/bond/tick

tellraw @s ["", {"translate": "zy.mp.bond.level", "fallback": "◆ Lasting bond, level %s: the shared Resonance grows in you.", "color": "#a569f0", "with": [{"score": {"name": "#bl", "objective": "zy.tmp"}}]}]
execute at @s run playsound zy:tier.up player @s ~ ~ ~ 0.5 1.4
