# as a Siphon source, every second
function zy:type/siphon/yield
execute if entity @s[tag=zy.resist] run return 0
execute if score @s zy.i0 matches 0 run return 0
# the source pays: Weakness and Slowness for a being (stronger at full IN), Hunger for a player
execute unless entity @s[type=player] if score @s zy.i0 matches 1..3 run effect give @s minecraft:weakness 2 0 true
execute unless entity @s[type=player] if score @s zy.i0 matches 4 run effect give @s minecraft:weakness 2 1 true
execute unless entity @s[type=player] if score @s zy.i0 matches 2..3 run effect give @s minecraft:slowness 2 0 true
execute unless entity @s[type=player] if score @s zy.i0 matches 4 run effect give @s minecraft:slowness 2 1 true
execute if entity @s[type=player] if score @s zy.i0 matches 1..2 run effect give @s minecraft:hunger 2 4 true
execute if entity @s[type=player] if score @s zy.i0 matches 3.. run effect give @s minecraft:hunger 2 9 true
effect give @a[tag=zy.cur,limit=1] minecraft:regeneration 2 0 true
scoreboard players add @a[tag=zy.cur,limit=1] zy.sync 1
execute if score #g zy.tmp matches ..0 run return 0
scoreboard players operation @a[tag=zy.cur,limit=1] zy.res += #g zy.tmp
scoreboard players operation @s zy.given += #g zy.tmp
# feeds you; once your Flux is full the surplus is stored and turns into Absorption (core/second, tier 5+)
execute if score @a[tag=zy.cur,limit=1] zy.food matches ..19 run scoreboard players operation @a[tag=zy.cur,limit=1] zy.gain += #g zy.tmp
execute if score @a[tag=zy.cur,limit=1] zy.food matches 20.. run scoreboard players operation @a[tag=zy.cur,limit=1] zy.ovf += #g zy.tmp
particle dust{color:[0.65,0.41,0.94],scale:1.2} ~ ~1 ~ 0.3 0.4 0.3 0 10 force
execute if score #fat zy.tmp matches 75.. run particle minecraft:smoke ~ ~1 ~ 0.25 0.4 0.25 0.01 3 force
