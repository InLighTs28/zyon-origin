#> zy:seal/chan
#
# Ouvre toutes les jauges d'un nouveau porteur à 100 % dès la pose. Lire un score absent avec « operation » le
# crée à 0 : sans cette ligne, l'affichage du lien fermait les jauges avant seal/wear.
#
# Exécutée en tant que le porteur
#
# Appelée par : zy:seal/new, zy:seal/wear
# Scores : zy.i0, zy.i1, zy.o1, zy.i3, zy.o3, zy.i4, zy.o4, zy.o5, zy.i6 (définitions dans docs/GLOSSAIRE.md)

scoreboard players set @s zy.i0 4
scoreboard players set @s zy.i1 4
scoreboard players set @s zy.o1 4
scoreboard players set @s zy.i3 4
scoreboard players set @s zy.o3 4
scoreboard players set @s zy.i4 4
scoreboard players set @s zy.o4 4
scoreboard players set @s zy.o5 4
scoreboard players set @s zy.i6 4
tag @s add zy.chn
function zy:util/foe
