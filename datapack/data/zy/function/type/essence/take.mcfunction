# as a giving bearer: share = its stat x efficiency x IN/4 x network rate, never more than what is left of your cap
scoreboard players set #x zy.tmp 0
execute if score @s zy.xs matches 0 store result score #x zy.tmp run attribute @s minecraft:generic.armor get 100
execute if score @s zy.xs matches 1 store result score #x zy.tmp run attribute @s minecraft:generic.attack_damage get 100
execute if score @s zy.xs matches 2 store result score #x zy.tmp run attribute @s minecraft:generic.max_health get 100
# what it already gives is part of its real stat
scoreboard players operation #x zy.tmp -= @s zy.xg
execute if score #x zy.tmp matches ..0 run scoreboard players set #x zy.tmp 0
scoreboard players operation #x zy.tmp *= @s zy.eff
scoreboard players operation #x zy.tmp /= #100 zy.tmp
scoreboard players operation #x zy.tmp *= @s zy.i6
scoreboard players operation #x zy.tmp /= #k4 zy.tmp
scoreboard players operation #x zy.tmp *= #rate zy.tmp
scoreboard players operation #x zy.tmp /= #100 zy.tmp
execute if score @s zy.xs matches 0 if score #x zy.tmp > #ba zy.tmp run scoreboard players operation #x zy.tmp = #ba zy.tmp
execute if score @s zy.xs matches 0 run scoreboard players operation #ba zy.tmp -= #x zy.tmp
execute if score @s zy.xs matches 0 run scoreboard players operation #ta zy.tmp += #x zy.tmp
execute if score @s zy.xs matches 1 if score #x zy.tmp > #bt zy.tmp run scoreboard players operation #x zy.tmp = #bt zy.tmp
execute if score @s zy.xs matches 1 run scoreboard players operation #bt zy.tmp -= #x zy.tmp
execute if score @s zy.xs matches 1 run scoreboard players operation #tt zy.tmp += #x zy.tmp
execute if score @s zy.xs matches 2 if score #x zy.tmp > #bh zy.tmp run scoreboard players operation #x zy.tmp = #bh zy.tmp
execute if score @s zy.xs matches 2 run scoreboard players operation #bh zy.tmp -= #x zy.tmp
execute if score @s zy.xs matches 2 run scoreboard players operation #th zy.tmp += #x zy.tmp
scoreboard players set #new zy.tmp 0
scoreboard players operation #new zy.tmp -= #x zy.tmp
execute unless score #new zy.tmp = @s zy.xg run function zy:type/essence/bset
execute if score #x zy.tmp matches 1.. run particle dust{color:[1.0,0.78,0.22],scale:0.7} ~ ~1 ~ 0.3 0.4 0.3 0 2 force
