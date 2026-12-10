#> zy:core/end
#
# Ferme le contexte ouvert par zy:core/begin : retire zy.cur, zy.owned, zy.mine, zy.tgt et zy.iso. Sans cette
# fonction, le ZyoN suivant traité dans le même tick verrait les sceaux du précédent comme les siens.
#
# Appelée par : zy:core/pulse, zy:core/remove, zy:core/sever, zy:core/tick, zy:debug/collapse, zy:debug/event, et 9 autres

tag @e[tag=zy.mine] remove zy.mine
tag @e[tag=zy.owned] remove zy.owned
tag @e[tag=zy.tgt] remove zy.tgt
tag @s remove zy.iso
tag @s remove zy.cur
