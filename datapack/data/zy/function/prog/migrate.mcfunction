#> zy:prog/migrate
#
# Une seule fois par ZyoN (zy.prv) : donne les Empreintes que son ancien palier donnait avant leur arrivée,
# sans notifications en rafale. Exemple de migration de sauvegarde après un changement de règles.
#
# Appelée par : zy:prog/second
# Scores : zy.pr2, zy.pr3, zy.pr4, zy.pr5, zy.pr6, zy.pr7, zy.prn, zy.hlt, zy.dkt, zy.dvn, zy.dve, zy.mvt et
# 63 autres (définitions dans docs/GLOSSAIRE.md)

# en tant que ZyoN, une seule fois : les Empreintes du palier qu'il avait déjà (sans avalanche de notifications pour les autres)
scoreboard players add @s zy.pr2 0
scoreboard players add @s zy.pr3 0
scoreboard players add @s zy.pr4 0
scoreboard players add @s zy.pr5 0
scoreboard players add @s zy.pr6 0
scoreboard players add @s zy.pr7 0
scoreboard players add @s zy.prn 0
scoreboard players add @s zy.hlt 0
scoreboard players add @s zy.dkt 0
scoreboard players add @s zy.dvn 0
scoreboard players add @s zy.dve 0
scoreboard players add @s zy.mvt 0
scoreboard players add @s zy.ept 0
scoreboard players add @s zy.epx 0
scoreboard players add @s zy.epz 0
scoreboard players add @s zy.rlt 0
scoreboard players add @s zy.pwt 0
scoreboard players add @s zy.pcg 0
scoreboard players add @s zy.pgw 0
scoreboard players add @s zy.avv 0
scoreboard players add @s zy.avn 0
scoreboard players add @s zy.av2 0
scoreboard players add @s zy.av3 0
scoreboard players add @s zy.av4 0
scoreboard players add @s zy.av5 0
scoreboard players add @s zy.av6 0
scoreboard players add @s zy.av7 0
scoreboard players add @s zy.qx2 0
scoreboard players add @s zy.qx3 0
scoreboard players add @s zy.qx4 0
scoreboard players add @s zy.qx5 0
scoreboard players add @s zy.qx6 0
scoreboard players add @s zy.qx7 0
scoreboard players add @s zy.qz2 0
scoreboard players add @s zy.qz3 0
scoreboard players add @s zy.qz4 0
scoreboard players add @s zy.qz5 0
scoreboard players add @s zy.qz6 0
scoreboard players add @s zy.qz7 0
scoreboard players add @s zy.qd2 0
scoreboard players add @s zy.qd3 0
scoreboard players add @s zy.qd4 0
scoreboard players add @s zy.qd5 0
scoreboard players add @s zy.qd6 0
scoreboard players add @s zy.qd7 0
scoreboard players add @s zy.qw2 0
scoreboard players add @s zy.qw3 0
scoreboard players add @s zy.qw4 0
scoreboard players add @s zy.qw5 0
scoreboard players add @s zy.qw6 0
scoreboard players add @s zy.qw7 0
scoreboard players add @s zy.pt2 0
scoreboard players add @s zy.pt3 0
scoreboard players add @s zy.pt4 0
scoreboard players add @s zy.pt5 0
scoreboard players add @s zy.pt6 0
scoreboard players add @s zy.pt7 0
scoreboard players add @s zy.pc2 0
scoreboard players add @s zy.pc3 0
scoreboard players add @s zy.pc4 0
scoreboard players add @s zy.pc5 0
scoreboard players add @s zy.pc6 0
scoreboard players add @s zy.pc7 0
scoreboard players add @s zy.disc 0
scoreboard players add @s zy.sdim 0
scoreboard players add @s zy.sst 0
scoreboard players add @s zy.sid 0
scoreboard players add @s zy.sgs 0
scoreboard players add @s zy.sact 0
scoreboard players add @s zy.rlast 0
scoreboard players add @s zy.khl 0
scoreboard players add @s zy.pch 0
execute if score @s zy.tier matches 1.. run scoreboard players set @s zy.pr2 1
execute if score @s zy.tier matches 2.. run scoreboard players set @s zy.pr3 1
execute if score @s zy.tier matches 3.. run scoreboard players set @s zy.pr4 1
execute if score @s zy.tier matches 4.. run scoreboard players set @s zy.pr5 1
execute if score @s zy.tier matches 5.. run scoreboard players set @s zy.pr6 1
execute if score @s zy.tier matches 6.. run scoreboard players set @s zy.pr7 1
execute if score @s zy.pr2 matches 1 run advancement grant @s only zy:zyon/print_relay
execute if score @s zy.pr3 matches 1 run advancement grant @s only zy:zyon/print_momentum
execute if score @s zy.pr4 matches 1 run advancement grant @s only zy:zyon/print_alteration
execute if score @s zy.pr5 matches 1 run advancement grant @s only zy:zyon/print_perception
execute if score @s zy.pr6 matches 1 run advancement grant @s only zy:zyon/print_transfusion
execute if score @s zy.pr7 matches 1 run advancement grant @s only zy:zyon/print_anchor
execute if score @s zy.pr2 matches 0 run advancement revoke @s only zy:zyon/print_relay
execute if score @s zy.pr3 matches 0 run advancement revoke @s only zy:zyon/print_momentum
execute if score @s zy.pr4 matches 0 run advancement revoke @s only zy:zyon/print_alteration
execute if score @s zy.pr5 matches 0 run advancement revoke @s only zy:zyon/print_perception
execute if score @s zy.pr6 matches 0 run advancement revoke @s only zy:zyon/print_transfusion
execute if score @s zy.pr7 matches 0 run advancement revoke @s only zy:zyon/print_anchor
scoreboard players operation @s zy.rlast = @s zy.res
function zy:prog/count
scoreboard players set @s zy.prv 1
