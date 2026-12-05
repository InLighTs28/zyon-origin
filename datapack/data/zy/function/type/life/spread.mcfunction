# as a Life bearer that just lost HP: it sends (rate x IN) of the wound, split between the bearers that receive (OUT > 0),
# and gets back what was really delivered. Redistribution only: the network adds no damage.
tag @s add zy.src
scoreboard players operation #d zy.tmp = @s zy.dmg
scoreboard players operation #d zy.tmp *= #rate zy.tmp
scoreboard players operation #d zy.tmp /= #100 zy.tmp
scoreboard players operation #d zy.tmp *= @s zy.i1
scoreboard players operation #d zy.tmp /= #k4 zy.tmp
execute store result score #n zy.tmp if entity @e[tag=zy.mine,tag=zy.s1,tag=!zy.src,tag=!zy.iso,scores={zy.o1=1..}]
execute if score #n zy.tmp matches 2.. run scoreboard players operation #d zy.tmp /= #n zy.tmp
scoreboard players set #tot zy.tmp 0
execute if score #d zy.tmp matches 1.. if score #n zy.tmp matches 1.. as @e[tag=zy.mine,tag=zy.s1,tag=!zy.src,tag=!zy.iso,scores={zy.o1=1..}] at @s run function zy:type/life/receive
execute if score #tot zy.tmp matches 1.. run function zy:type/life/heal_mark
tag @s remove zy.src
