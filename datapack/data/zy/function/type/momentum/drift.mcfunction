# as a Momentum bearer with OUT > 0, every half second. Mode (per bearer, emitter OPTION): 0 pull beyond 4 m, 1 push under 7 m,
# 2 leash: pulled beyond 6 m, pushed under 3 m (escort a villager, keep a mob at bay)
scoreboard players set #dir zy.tmp 0
execute if score @s zy.mm matches 0 unless entity @a[tag=zy.cur,limit=1,distance=..4] run scoreboard players set #dir zy.tmp 1
execute if score @s zy.mm matches 1 if entity @a[tag=zy.cur,limit=1,distance=..7] run scoreboard players set #dir zy.tmp -1
execute if score @s zy.mm matches 2 unless entity @a[tag=zy.cur,limit=1,distance=..6] run scoreboard players set #dir zy.tmp 1
execute if score @s zy.mm matches 2 if entity @a[tag=zy.cur,limit=1,distance=..3] run scoreboard players set #dir zy.tmp -1
execute unless score #dir zy.tmp matches 0 run function zy:type/momentum/pull
