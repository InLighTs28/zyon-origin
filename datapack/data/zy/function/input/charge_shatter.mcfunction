#> zy:input/charge_shatter
#
# Charge la main pour briser un sceau.
#
# Appelée par : zy:input/p_release
# Scores :
#   zy.charge  1 pendant qu'un toucher chargé est armé.
#   zy.cmode   mode du toucher chargé (1 normal, 2 à travers les blocs…).
#   zy.a11     augmentation « Charge persistante » : rang acheté (0 = non prise).

scoreboard players set @s zy.charge 100
scoreboard players set @s zy.cmode 2
function zy:msg/charge_shatter
execute if score @s zy.a11 matches 1 run scoreboard players set @s zy.charge 200
playsound zy:seal.charge player @s ~ ~ ~ 0.5 1.4
function zy:hud/state
function zy:aim/shatter
