#> zy:hud/chrono
#
# Minuteurs autour du réticule, à chaque tick. L'anneau et l'arc haut-gauche sont animés par le client : on
# n'envoie qu'une fois le début, la durée et le mode, et le client anime seul (beaucoup moins de trafic). Les
# trois autres arcs changent une fois par seconde. Une valeur n'est renvoyée que si elle a changé (comparaison
# avec les scores zy.q*, qui gardent la dernière valeur envoyée).
#
# Appelée par : zy:core/tick
# Scores : zy.hpcd, zy.pulsecd, zy.hrdy, zy.view, zy.qtr, zy.qbl, zy.qbr (définitions dans docs/GLOSSAIRE.md)

# ZyoN · chronos du réticule (généré par zy_smooth.py) · chaque tick entre core/begin et core/end
# anneau + arc haut-gauche minutés par le client (envoyés une fois) ; les trois autres arcs changent une fois par seconde
execute if score @s zy.hpcd matches 1.. if score @s zy.pulsecd matches ..0 run function zy:hud/chrono_ready
scoreboard players operation @s zy.hpcd = @s zy.pulsecd
scoreboard players remove @s[scores={zy.hrdy=1..}] zy.hrdy 1
execute store result score #gt zy.tmp run time query gametime
scoreboard players operation #gt zy.tmp %= #1m zy.tmp
function zy:hud/chrono/s_ring
function zy:hud/chrono/s_tl
scoreboard players set #q_tr zy.tmp 0
scoreboard players set #q_bl zy.tmp 0
scoreboard players set #q_br zy.tmp 0
execute if score @s zy.view matches 1.. store result score #ok zy.tmp run function zy:hud/chrono/event
execute if score @s zy.view matches 1.. if score #ok zy.tmp matches 1 run scoreboard players operation #q_tr zy.tmp = #ce zy.tmp
execute if score @s zy.view matches 1.. store result score #ok zy.tmp run function zy:hud/chrono/drift
execute if score @s zy.view matches 1.. if score #ok zy.tmp matches 1 run scoreboard players operation #q_bl zy.tmp = #ce zy.tmp
execute if score @s zy.view matches 1.. store result score #ok zy.tmp run function zy:hud/chrono/integ
execute if score @s zy.view matches 1.. if score #ok zy.tmp matches 1 run scoreboard players operation #q_br zy.tmp = #ce zy.tmp
execute unless score @s zy.qtr = #q_tr zy.tmp run function zy:hud/chrono/push_tr
execute unless score @s zy.qbl = #q_bl zy.tmp run function zy:hud/chrono/push_bl
execute unless score @s zy.qbr = #q_br zy.tmp run function zy:hud/chrono/push_br
