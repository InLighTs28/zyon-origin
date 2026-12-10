#> zy:seal/has_it_self
#
# Même question, vue depuis l'être lui-même.
#
# Appelée par : zy:debug/force_apply
# Scores :
#   zy.sel     sceau sélectionné : 0 Siphon, 1 Vie, 2 Relais, 3 Élan, 4 Altération, 5 Perception, 6 Transfusion, 7 Ancre.

scoreboard players set #d zy.tmp 0
execute if score @a[tag=zy.cur,limit=1] zy.sel matches 0 if entity @s[tag=zy.s0] run scoreboard players set #d zy.tmp 1
execute if score @a[tag=zy.cur,limit=1] zy.sel matches 1 if entity @s[tag=zy.s1] run scoreboard players set #d zy.tmp 1
execute if score @a[tag=zy.cur,limit=1] zy.sel matches 2 if entity @s[tag=zy.s2] run scoreboard players set #d zy.tmp 1
execute if score @a[tag=zy.cur,limit=1] zy.sel matches 3 if entity @s[tag=zy.s3] run scoreboard players set #d zy.tmp 1
execute if score @a[tag=zy.cur,limit=1] zy.sel matches 4 if entity @s[tag=zy.s4] run scoreboard players set #d zy.tmp 1
execute if score @a[tag=zy.cur,limit=1] zy.sel matches 5 if entity @s[tag=zy.s5] run scoreboard players set #d zy.tmp 1
execute if score @a[tag=zy.cur,limit=1] zy.sel matches 6 if entity @s[tag=zy.s6] run scoreboard players set #d zy.tmp 1
execute if score @a[tag=zy.cur,limit=1] zy.sel matches 7 if entity @s[tag=zy.s7] run scoreboard players set #d zy.tmp 1
execute if score @a[tag=zy.cur,limit=1] zy.sel matches 8 if entity @s[tag=zy.s8] run scoreboard players set #d zy.tmp 1
execute if score @a[tag=zy.cur,limit=1] zy.sel matches 5 if entity @s[tag=zy.s8] run scoreboard players set #d zy.tmp 1
