# as the ZyoN: 3 Flux of surplus siphoned at full hunger = a shield (Absorption I from tier 5, II at tier 7, 30 s)
execute if score @s zy.tier matches 5..6 run effect give @s minecraft:absorption 30 0 true
execute if score @s zy.tier matches 7.. run effect give @s minecraft:absorption 30 1 true
execute if score @s zy.tier matches 5.. run playsound zy:net.confirm player @s ~ ~ ~ 0.5 1.6
execute if score @s zy.tier matches 5.. run particle minecraft:wax_on ~ ~1 ~ 0.4 0.6 0.4 0.5 12 force
scoreboard players set @s zy.ovf 0
