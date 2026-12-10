#> zy:seal/has_it
#
# Le sceau sélectionné est-il déjà sur la cible ? (#d = 1 si oui).
#
# Appelée par : zy:seal/place_check
# Scores :
#   zy.sel     sceau sélectionné : 0 Siphon, 1 Vie, 2 Relais, 3 Élan, 4 Altération, 5 Perception, 6 Transfusion, 7 Ancre.

scoreboard players set #d zy.tmp 0
execute if score @s zy.sel matches 0 if entity @e[tag=zy.tgt,tag=zy.s0] run scoreboard players set #d zy.tmp 1
execute if score @s zy.sel matches 1 if entity @e[tag=zy.tgt,tag=zy.s1] run scoreboard players set #d zy.tmp 1
execute if score @s zy.sel matches 2 if entity @e[tag=zy.tgt,tag=zy.s2] run scoreboard players set #d zy.tmp 1
execute if score @s zy.sel matches 3 if entity @e[tag=zy.tgt,tag=zy.s3] run scoreboard players set #d zy.tmp 1
execute if score @s zy.sel matches 4 if entity @e[tag=zy.tgt,tag=zy.s4] run scoreboard players set #d zy.tmp 1
execute if score @s zy.sel matches 5 if entity @e[tag=zy.tgt,tag=zy.s5] run scoreboard players set #d zy.tmp 1
execute if score @s zy.sel matches 6 if entity @e[tag=zy.tgt,tag=zy.s6] run scoreboard players set #d zy.tmp 1
execute if score @s zy.sel matches 7 if entity @e[tag=zy.tgt,tag=zy.s7] run scoreboard players set #d zy.tmp 1
execute if score @s zy.sel matches 8 if entity @e[tag=zy.tgt,tag=zy.s8] run scoreboard players set #d zy.tmp 1
execute if score @s zy.sel matches 5 if entity @e[tag=zy.tgt,tag=zy.s8] run scoreboard players set #d zy.tmp 1
