tag @e[tag=zy.owned,tag=zy.mpull] remove zy.mpull
tag @e[tag=zy.owned,tag=zy.mpush] remove zy.mpush
tag @e[tag=zy.owned,tag=zy.mp1] remove zy.mp1
tag @e[tag=zy.owned,tag=zy.mp2] remove zy.mp2
tag @e[tag=zy.owned,tag=zy.mp3] remove zy.mp3
tag @e[tag=zy.owned,tag=zy.mp4] remove zy.mp4
tag @e[tag=zy.owned,tag=zy.mq1] remove zy.mq1
tag @e[tag=zy.owned,tag=zy.mq2] remove zy.mq2
tag @e[tag=zy.owned,tag=zy.mq3] remove zy.mq3
tag @e[tag=zy.owned,tag=zy.mq4] remove zy.mq4
execute as @e[tag=zy.mine,tag=zy.s3,tag=!zy.cur,tag=!zy.resist,scores={zy.o3=1..}] at @s run function zy:type/momentum/drift
execute if score @s zy.tier matches 6.. if predicate zy:sneaking if entity @s[nbt={OnGround:0b}] run effect give @e[tag=zy.mine,tag=zy.s3,tag=!zy.cur,tag=!zy.resist,scores={zy.o3=1..}] minecraft:levitation 1 1 true
function zy:hud/update
