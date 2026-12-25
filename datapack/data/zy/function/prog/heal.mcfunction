#> zy:prog/heal
#
# Résonance pour les soins de Vie donnés à un allié (pas à un monstre ni à soi), ×2 par dixième de PV.
#
# Exécutée en tant que le porteur soigné ; #tot = dixièmes de PV soignés.
#
# Appelée par : zy:type/life/spread
# Scores :
#   zy.hlt     Empreinte de la Transfusion : dixièmes de PV soignés aux alliés (1000 = une trace, remis à 0 ensuite).
#   zy.res     Résonance accumulée : l'expérience du ZyoN, qui fait monter le palier.
#   zy.a15     augmentation « clef Écho vital » : rang acheté (0 = non prise).

# en tant que porteur blessé qu'un sceau de Vie vient de soigner (#tot dixièmes de PV) : un allié, pas un monstre, pas le ZyoN
execute if data entity @s Owner run tag @a[tag=zy.cur,limit=1] add zy.prt6
scoreboard players operation @a[tag=zy.cur,limit=1] zy.hlt += #tot zy.tmp
scoreboard players operation #rw zy.tmp = #tot zy.tmp
scoreboard players operation #rw zy.tmp += #tot zy.tmp
scoreboard players operation @a[tag=zy.cur,limit=1] zy.res += #rw zy.tmp
execute if score @a[tag=zy.cur,limit=1] zy.a15 matches 1 run function zy:prog/key/vital
