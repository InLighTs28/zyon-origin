#> zy:core/swap
#
# Échange rapide entre le Siphon et le dernier sceau utilisé (zy.last).
#
# Appelée par : zy:rcon/release
# Scores :
#   zy.sel     sceau sélectionné : 0 Siphon, 1 Vie, 2 Relais, 3 Élan, 4 Altération, 5 Perception, 6 Transfusion, 7 Ancre.
#   zy.last    dernier sceau choisi, pour y revenir après un échange rapide.

execute unless score @s zy.sel matches 0 run return run function zy:core/swap_to_siphon
execute if score @s zy.last matches 8 run scoreboard players set @s zy.last 5
execute unless score @s zy.last matches 1.. run scoreboard players set @s zy.last 1
scoreboard players operation @s zy.sel = @s zy.last
function zy:core/announce
