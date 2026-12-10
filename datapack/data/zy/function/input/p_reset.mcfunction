#> zy:input/p_reset
#
# Arrête le comptage de l'appui.
#
# Appelée par : zy:debug/cooldowns, zy:input/p_hold, zy:input/p_release
# Scores :
#   zy.hold    ticks pendant lesquels la touche est maintenue.

tag @s remove zy.holdp
scoreboard players set @s zy.hold 0
