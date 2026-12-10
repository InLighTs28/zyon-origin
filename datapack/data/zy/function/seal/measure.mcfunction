#> zy:seal/measure
#
# Mesure la demi-largeur de la hitbox de l'être, au vingtième de bloc, pour adapter la taille de l'anneau.
# Astuce : @s[dx=0,dy=0,dz=0] ne réussit que si la hitbox touche le volume testé ; on décale le volume de 0,05
# en 0,05 et on garde le dernier qui touche.
#
# Exécutée en tant que et à la position de l'être.
#
# Appelée par : zy:seal/new
# Scores :
#   zy.hw      sur un porteur : demi-largeur mesurée de sa hitbox, en centièmes de bloc (voir seal/measure).
#   zy.rs      sur un porteur : rayon de l'anneau calculé à partir de zy.hw.

scoreboard players set @s zy.hw 25
# Astuce de mesure : @s[dx=0,dy=0,dz=0] est vrai si la hitbox de l'entité touche le bloc de 1×1×1 qui part de
# la position. En décalant cette position de 5 centièmes à chaque ligne, la dernière ligne vraie donne la
# demi-largeur de la hitbox. Les lignes sont dans l'ordre croissant : chaque ligne vraie écrase la précédente.
execute positioned ~0.05 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 5
execute positioned ~0.10 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 10
execute positioned ~0.15 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 15
execute positioned ~0.20 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 20
execute positioned ~0.25 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 25
execute positioned ~0.30 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 30
execute positioned ~0.35 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 35
execute positioned ~0.40 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 40
execute positioned ~0.45 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 45
execute positioned ~0.50 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 50
execute positioned ~0.55 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 55
execute positioned ~0.60 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 60
execute positioned ~0.65 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 65
execute positioned ~0.70 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 70
execute positioned ~0.75 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 75
execute positioned ~0.80 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 80
execute positioned ~0.85 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 85
execute positioned ~0.90 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 90
execute positioned ~0.95 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 95
execute positioned ~1.00 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 100
execute positioned ~1.05 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 105
execute positioned ~1.10 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 110
execute positioned ~1.15 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 115
execute positioned ~1.20 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 120
execute positioned ~1.25 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 125
execute positioned ~1.30 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 130
execute positioned ~1.35 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 135
execute positioned ~1.40 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 140
execute positioned ~1.45 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 145
execute positioned ~1.50 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 150
execute positioned ~1.55 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 155
execute positioned ~1.60 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 160
execute positioned ~1.65 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 165
execute positioned ~1.70 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 170
execute positioned ~1.75 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 175
execute positioned ~1.80 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 180
execute positioned ~1.85 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 185
execute positioned ~1.90 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 190
execute positioned ~1.95 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 195
execute positioned ~2.00 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 200
execute positioned ~2.05 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 205
execute positioned ~2.10 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 210
execute positioned ~2.15 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 215
execute positioned ~2.20 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 220
execute positioned ~2.25 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 225
execute positioned ~2.30 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 230
execute positioned ~2.35 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 235
execute positioned ~2.40 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 240
execute positioned ~2.45 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 245
execute positioned ~2.50 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 250
execute positioned ~2.55 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 255
execute positioned ~2.60 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 260
execute positioned ~2.65 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 265
execute positioned ~2.70 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 270
execute positioned ~2.75 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 275
execute positioned ~2.80 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 280
execute positioned ~2.85 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 285
execute positioned ~2.90 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 290
execute positioned ~2.95 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 295
execute positioned ~3.00 ~0.05 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run scoreboard players set @s zy.hw 300
scoreboard players operation @s zy.rs = @s zy.hw
scoreboard players add @s zy.rs 4
scoreboard players set #k zy.tmp 945
scoreboard players operation @s zy.rs *= #k zy.tmp
scoreboard players operation @s zy.rs /= #100 zy.tmp
