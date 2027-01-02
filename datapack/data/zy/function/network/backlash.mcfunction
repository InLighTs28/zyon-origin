#> zy:network/backlash
#
# Contrecoup : le réseau blesse le ZyoN (2 dégâts, 1 avec l'augmentation Pare-chocs) et coûte 2 Flux. Type de
# dégât zy:backlash, pour que le message de mort soit le bon.
#
# Appelée par : zy:core/blackout, zy:ev/casc_fail, zy:ev/intr_fail, zy:network/collapse, zy:network/link_cut
# Scores :
#   zy.vit     cœurs du joueur en PV entiers, tenus à jour par le jeu (évite de lire son NBT).
#   zy.a3      augmentation « Disjoncteur » : rang acheté (0 = non prise).
#   zy.cost    Flux à retirer au ZyoN au prochain passage du pouvoir zy:engine.

execute unless score @a[tag=zy.cur,limit=1] zy.vit matches ..4 unless score @a[tag=zy.cur,limit=1] zy.a3 matches 1 run damage @a[tag=zy.cur,limit=1] 2 zy:backlash
execute unless score @a[tag=zy.cur,limit=1] zy.vit matches ..4 if score @a[tag=zy.cur,limit=1] zy.a3 matches 1 run damage @a[tag=zy.cur,limit=1] 1 zy:backlash
scoreboard players add @a[tag=zy.cur,limit=1] zy.cost 20
