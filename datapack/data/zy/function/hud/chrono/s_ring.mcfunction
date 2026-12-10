#> zy:hud/chrono/s_ring
#
# Choisit le minuteur de l'anneau, par priorité : verrou, Serment, Impulsion, recharge, Transfusion, prêt. Le
# premier « t_* » qui renvoie 1 gagne.
#
# Appelée par : zy:hud/chrono
# Scores :
#   zy.view    1 quand le HUD est affiché (0 avec le tag zy.hudoff).

scoreboard players set #tm zy.tmp 0
scoreboard players set #tr zy.tmp 0
scoreboard players set #tl zy.tmp 1
execute unless score @s zy.view matches 1.. run return run function zy:hud/chrono/s_ring_push
execute store result score #ok zy.tmp run function zy:hud/chrono/t_lock
execute if score #ok zy.tmp matches 0 store result score #ok zy.tmp run function zy:hud/chrono/t_oath
execute if score #ok zy.tmp matches 0 store result score #ok zy.tmp run function zy:hud/chrono/t_pulse
execute if score #ok zy.tmp matches 0 store result score #ok zy.tmp run function zy:hud/chrono/t_pcd
execute if score #ok zy.tmp matches 0 store result score #ok zy.tmp run function zy:hud/chrono/t_ready
function zy:hud/chrono/s_ring_push
