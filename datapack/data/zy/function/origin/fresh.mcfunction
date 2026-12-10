#> zy:origin/fresh
#
# Premier choix de l'origine : identifiant, réglages par défaut, premier événement dans 1-2 jours.
#
# Exécutée en tant que le joueur, par le pouvoir zy:lifecycle.
#
# Appelée par : pouvoir lifecycle, zy:origin/added
# Scores :
#   zy.evcd    sur un sceau : ticks avant le prochain événement possible.
#   zy.sync    Sync : jauge d'harmonie, remplie par les découvertes. Elle débloque les bonus de seconde.
#   zy.spgiven points d'augmentation déjà donnés.
#   zy.sppend  points d'augmentation à dépenser.
#   zy.sigt    sur un sceau : ticks avant le prochain incident de signal (tirage aléatoire 90 à 150).

execute if entity @s[tag=zy.deny] run return 0
function zy:core/init
function zy:rcon/defaults
execute store result score @s zy.evcd run random value 1200..2400
scoreboard players set @s zy.sync 50
scoreboard players set @s zy.spgiven 0
scoreboard players set @s zy.sppend 0
function zy:core/stats
function zy:hud/update
tag @s add zy.cur
function zy:msg/boot
tag @s remove zy.cur
function zy:cfg/hud_guide
execute store result score @s zy.sigt run random value 90..150
