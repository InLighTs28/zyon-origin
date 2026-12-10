#> zy:link/read
#
# Lit le sceau affiché du porteur visé : type (#lt), rang et nombre de ses sceaux (#li / #ln), mode (#lm) et
# valeurs en direct (#v1 / #v2) pour la ligne sous l'anneau.
#
# Exécutée en tant que le porteur visé.
#
# Appelée par : zy:link/aim
# Scores :
#   zy.lpk     lequel des sceaux du porteur visé est affiché.
#   zy.stack   sur une entité : nombre de sceaux qu'elle porte (4 au plus).
#   zy.rr2     sur un Relais : carré de sa portée, pour comparer les distances sans racine carrée.
#   zy.i4      Altération : débit d'entrée (0 à 4).
#   zy.o4      Altération : débit de sortie (0 à 4).

# en tant que porteur visé. Entrée : #pk = lequel de ses sceaux (zy.lpk du joueur). Sortie : #lt type, #li / #ln = rang / nombre de sceaux,
# #lm mode, #v1 / #v2 valeurs en direct pour la ligne sous l'anneau.
function zy:seal/stack
scoreboard players operation #ln zy.tmp = @s zy.stack
execute if score #ln zy.tmp matches ..0 run scoreboard players set #ln zy.tmp 1
execute if score #pk zy.tmp matches ..-1 run scoreboard players set #pk zy.tmp 0
scoreboard players operation #pk zy.tmp %= #ln zy.tmp
scoreboard players set #lt zy.tmp 9
scoreboard players set #i zy.tmp 0
execute if entity @s[tag=zy.s0] if score #lt zy.tmp matches 9 if score #i zy.tmp = #pk zy.tmp run scoreboard players set #lt zy.tmp 0
execute if entity @s[tag=zy.s0] run scoreboard players add #i zy.tmp 1
execute if entity @s[tag=zy.s1] if score #lt zy.tmp matches 9 if score #i zy.tmp = #pk zy.tmp run scoreboard players set #lt zy.tmp 1
execute if entity @s[tag=zy.s1] run scoreboard players add #i zy.tmp 1
execute if entity @s[tag=zy.s2] if score #lt zy.tmp matches 9 if score #i zy.tmp = #pk zy.tmp run scoreboard players set #lt zy.tmp 2
execute if entity @s[tag=zy.s2] run scoreboard players add #i zy.tmp 1
execute if entity @s[tag=zy.s3] if score #lt zy.tmp matches 9 if score #i zy.tmp = #pk zy.tmp run scoreboard players set #lt zy.tmp 3
execute if entity @s[tag=zy.s3] run scoreboard players add #i zy.tmp 1
execute if entity @s[tag=zy.s4] if score #lt zy.tmp matches 9 if score #i zy.tmp = #pk zy.tmp run scoreboard players set #lt zy.tmp 4
execute if entity @s[tag=zy.s4] run scoreboard players add #i zy.tmp 1
execute if entity @s[tag=zy.s5] if score #lt zy.tmp matches 9 if score #i zy.tmp = #pk zy.tmp run scoreboard players set #lt zy.tmp 5
execute if entity @s[tag=zy.s5] run scoreboard players add #i zy.tmp 1
execute if entity @s[tag=zy.s6] if score #lt zy.tmp matches 9 if score #i zy.tmp = #pk zy.tmp run scoreboard players set #lt zy.tmp 6
execute if entity @s[tag=zy.s6] run scoreboard players add #i zy.tmp 1
execute if entity @s[tag=zy.s7] if score #lt zy.tmp matches 9 if score #i zy.tmp = #pk zy.tmp run scoreboard players set #lt zy.tmp 7
execute if entity @s[tag=zy.s7] run scoreboard players add #i zy.tmp 1
execute if entity @s[tag=zy.s8] if score #lt zy.tmp matches 9 if score #i zy.tmp = #pk zy.tmp run scoreboard players set #lt zy.tmp 8
execute if entity @s[tag=zy.s8] run scoreboard players add #i zy.tmp 1
scoreboard players operation #li zy.tmp = #pk zy.tmp
scoreboard players add #li zy.tmp 1
scoreboard players set #lm zy.tmp 0
execute if score #lt zy.tmp matches 0 run function zy:link/val/siphon
execute if score #lt zy.tmp matches 1 run function zy:link/val/life
execute if score #lt zy.tmp matches 2 run scoreboard players operation #v1 zy.tmp = @a[tag=zy.cur,limit=1] zy.rr2
execute if score #lt zy.tmp matches 3 run function zy:link/val/momentum
execute if score #lt zy.tmp matches 4 run scoreboard players operation #v1 zy.tmp = @s zy.i4
execute if score #lt zy.tmp matches 4 run scoreboard players operation #v2 zy.tmp = @s zy.o4
execute if score #lt zy.tmp matches 4 run scoreboard players set #k25 zy.tmp 25
execute if score #lt zy.tmp matches 4 run scoreboard players operation #v1 zy.tmp *= #k25 zy.tmp
execute if score #lt zy.tmp matches 4 run scoreboard players operation #v2 zy.tmp *= #k25 zy.tmp
execute if score #lt zy.tmp matches 5 run scoreboard players set #v1 zy.tmp 6
execute if score #lt zy.tmp matches 6 run function zy:link/val/transfusion
