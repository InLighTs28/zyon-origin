#> zy:input/charge_seal
#
# Charge la main pour sceller (5 s, 10 s avec l'augmentation Main tenace).
#
# Appelée par : zy:dial/close, zy:input/p_release
# Scores :
#   zy.charge  1 pendant qu'un toucher chargé est armé.
#   zy.cmode   mode du toucher chargé (1 normal, 2 à travers les blocs…).
#   zy.a11     augmentation « Charge persistante » : rang acheté (0 = non prise).

scoreboard players set @s zy.charge 100
scoreboard players set @s zy.cmode 1
function zy:msg/charge_seal
execute if score @s zy.a11 matches 1 run scoreboard players set @s zy.charge 200
playsound zy:net.confirm player @s ~ ~ ~ 0.4 2
playsound zy:net.anchor player @s ~ ~ ~ 0.5 1.6
function zy:hud/state
