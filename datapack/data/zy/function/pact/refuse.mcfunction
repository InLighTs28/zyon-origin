scoreboard players operation #pp zy.tmp = @s zy.req
scoreboard players reset @s zy.req
tag @s add zy.pactme
execute as @a[tag=zy.z] if score @s zy.pid = #pp zy.tmp run tellraw @s ["", {"text": "◆ ", "color": "#ff5a5a"}, {"selector": "@a[tag=zy.pactme,limit=1]", "color": "white"}, {"translate": "zy.pact.told_no", "fallback": " refused your pact.", "color": "gray"}]
tag @s remove zy.pactme
tellraw @s ["", {"text": "◆ ", "color": "#ff5a5a"}, {"translate": "zy.pact.refused", "fallback": "Pact refused.", "color": "gray"}]
