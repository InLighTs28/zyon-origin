#> zy:hud/plate
#
# Plaque décorative derrière les notifications du haut de l'écran, à chaque tick : ouverture, balayage, fondu.
# Rien si aucun message n'est affiché.
#
# Appelée par : zy:core/tick
# Scores : zy.msg, zy.con, zy.note, zy.nlast, zy.mprev, zy.qplw, zy.nage, zy.qplt (définitions dans
# docs/GLOSSAIRE.md)

# plaque sci-fi derrière les notifications du haut-centre (généré par zy_plate.py) · chaque tick
execute unless score @s zy.msg matches 1.. run return run function zy:hud/plate_off
execute if score @s zy.con matches 1.. run return run function zy:hud/plate_off
execute unless score @s zy.note = @s zy.nlast run function zy:hud/plate_new
execute if score @s zy.msg > @s zy.mprev run function zy:hud/plate_new
scoreboard players operation @s zy.mprev = @s zy.msg
execute if score @s zy.qplw matches 0 run return run function zy:hud/plate_off
execute if score @s zy.nage matches ..98 run scoreboard players add @s zy.nage 1
scoreboard players operation #pt zy.tmp = @s zy.nage
scoreboard players operation #pt zy.tmp *= #100 zy.tmp
scoreboard players operation #pm zy.tmp = @s zy.msg
execute if score #pm zy.tmp matches 100.. run scoreboard players set #pm zy.tmp 99
scoreboard players operation #pt zy.tmp += #pm zy.tmp
apoli:resource operation @s zy:hud/plate_t = #pt zy.tmp
scoreboard players set @s zy.qplt 1
