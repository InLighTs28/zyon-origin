#> zy:input/p_press
#
# Touche principale enfoncée : commence à compter la durée d'appui.
#
# Exécutée en tant que le ZyoN, par le pouvoir zy:place (apoli:action_on_key_press).
#
# Appelée par : pouvoir place
# Scores :
#   zy.hold    ticks pendant lesquels la touche est maintenue.
#   zy.act     action demandée par la touche du pouvoir zy:place (1 poser, 4 accroupi = retirer…).

tag @s add zy.holdp
scoreboard players set @s zy.hold 1
scoreboard players set @s zy.act 0
