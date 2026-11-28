# wheel down: IN, or OUT while sneaking, on the link in sight
execute if predicate zy:sneaking as @e[tag=zy.lsel,limit=1] run scoreboard players remove @s zy.lout 1
execute unless predicate zy:sneaking as @e[tag=zy.lsel,limit=1] run scoreboard players remove @s zy.lin 1
execute as @e[tag=zy.lsel,limit=1] if score @s zy.lin matches 5.. run scoreboard players set @s zy.lin 4
execute as @e[tag=zy.lsel,limit=1] if score @s zy.lin matches ..-1 run scoreboard players set @s zy.lin 0
execute as @e[tag=zy.lsel,limit=1] if score @s zy.lout matches 5.. run scoreboard players set @s zy.lout 4
execute as @e[tag=zy.lsel,limit=1] if score @s zy.lout matches ..-1 run scoreboard players set @s zy.lout 0
playsound zy:ui.tick player @s ~ ~ ~ 0.5 1.1
