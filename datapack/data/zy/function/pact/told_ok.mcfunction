#> zy:pact/told_ok
#
# Confirme au ZyoN que le pacte est accepté.
#
# Appelée par : zy:pact/accept

tellraw @s ["", {"text": "◆ ", "color": "#60dc60"}, {"selector": "@a[tag=zy.pactme,limit=1]", "color": "white"}, {"translate": "zy.pact.told_ok", "fallback": " accepted your pact: touch them again to seal.", "color": "gray"}]
playsound zy:net.confirm player @s ~ ~ ~ 0.6 1.6
