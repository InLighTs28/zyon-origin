# nudge toward the ZyoN (#dir 1) or away (#dir -1), strength = OUT (1-4 = 25-100 %). No damage, no hurt animation, no aggro.
execute if entity @s[type=player] if score #dir zy.tmp matches 1 run function zy:type/momentum/tag_pull
execute if entity @s[type=player] if score #dir zy.tmp matches -1 run function zy:type/momentum/tag_push
particle dust{color:[0.25,0.61,1.00],scale:0.9} ~ ~1 ~ 0.3 0.5 0.3 0 5 force
execute if entity @s[type=player] run return 0
execute facing entity @a[tag=zy.cur,limit=1] feet run summon minecraft:marker ^ ^ ^1 {Tags:["zy.vec"]}
execute store result score #x0 zy.tmp run data get entity @s Pos[0] 1000
execute store result score #z0 zy.tmp run data get entity @s Pos[2] 1000
execute store result score #x1 zy.tmp run data get entity @e[type=marker,tag=zy.vec,limit=1] Pos[0] 1000
execute store result score #z1 zy.tmp run data get entity @e[type=marker,tag=zy.vec,limit=1] Pos[2] 1000
kill @e[type=marker,tag=zy.vec]
scoreboard players operation #x1 zy.tmp -= #x0 zy.tmp
scoreboard players operation #z1 zy.tmp -= #z0 zy.tmp
scoreboard players operation #x1 zy.tmp *= #dir zy.tmp
scoreboard players operation #z1 zy.tmp *= #dir zy.tmp
scoreboard players operation #x1 zy.tmp *= @s zy.o3
scoreboard players operation #z1 zy.tmp *= @s zy.o3
# OUT 4 = about 0.35 block/tick, gone in a few ticks with ground friction: a steady drift of ~1.5 blocks per second
execute store result entity @s Motion[0] double 0.0000875 run scoreboard players get #x1 zy.tmp
execute store result entity @s Motion[2] double 0.0000875 run scoreboard players get #z1 zy.tmp
