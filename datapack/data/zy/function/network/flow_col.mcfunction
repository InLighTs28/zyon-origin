#> zy:network/flow_col
#
# Choisit la couleur et le sens des impulsions de ce lien (#dir : 0 vers le porteur, 1 vers le ZyoN, 2 les
# deux).
#
# Appelée par : zy:network/flow_link
# Scores : zy.evt, zy.over, zy.integ, zy.i0, zy.i1, zy.i4, zy.i6, zy.i3, zy.o1, zy.o3, zy.o4, zy.o5
# (définitions dans docs/GLOSSAIRE.md)

# #dir : 0 vers l'extérieur (ZyoN → porteur), 1 vers l'intérieur (porteur → ZyoN), 2 les deux
scoreboard players set #dir zy.tmp 0
scoreboard players set #hot zy.tmp 0
scoreboard players set #fl zy.tmp 0
data modify storage zy:m f set value {r:"0.35",g:"0.9",b:"1.0",s:"0.9"}
execute if entity @s[tag=zy.s8] run data modify storage zy:m f set value {r:"0.25",g:"0.91",b:"0.91",s:"0.9"}
execute if entity @s[tag=zy.s7] run data modify storage zy:m f set value {r:"0.91",g:"0.31",b:"0.91",s:"0.9"}
execute if entity @s[tag=zy.s6] run data modify storage zy:m f set value {r:"1.0",g:"0.78",b:"0.22",s:"0.9"}
execute if entity @s[tag=zy.s5] run data modify storage zy:m f set value {r:"0.86",g:"0.89",b:"1.0",s:"0.9"}
execute if entity @s[tag=zy.s4] run data modify storage zy:m f set value {r:"0.38",g:"0.86",b:"0.38",s:"0.9"}
execute if entity @s[tag=zy.s3] run data modify storage zy:m f set value {r:"0.25",g:"0.61",b:"1.0",s:"0.9"}
execute if entity @s[tag=zy.s2] run data modify storage zy:m f set value {r:"1.0",g:"0.59",b:"0.16",s:"0.9"}
execute if entity @s[tag=zy.s1] run data modify storage zy:m f set value {r:"0.94",g:"0.25",b:"0.28",s:"0.9"}
execute if entity @s[tag=zy.s0] run data modify storage zy:m f set value {r:"0.65",g:"0.41",b:"0.94",s:"0.9"}
execute if score @s zy.evt matches 1.. run data modify storage zy:m f set value {r:"1.0",g:"0.8",b:"0.2",s:"1.1"}
execute if score @s zy.evt matches 1.. if entity @s[tag=zy.evdrift] run data modify storage zy:m f set value {r:"0.6",g:"0.4",b:"1.0",s:"1.1"}
execute if score @s zy.evt matches 1.. if entity @s[tag=zy.evecho] run data modify storage zy:m f set value {r:"0.25",g:"0.9",b:"0.85",s:"1.1"}
execute if score @s zy.evt matches 1.. if entity @s[tag=zy.evcasc] run data modify storage zy:m f set value {r:"1.0",g:"0.35",b:"0.9",s:"1.1"}
execute if score @s zy.over matches 1.. run data modify storage zy:m f set value {r:"1.0",g:"0.22",b:"0.22",s:"1.2"}
execute if score @s zy.over matches 1.. run scoreboard players set #hot zy.tmp 1
execute if score @s zy.integ matches ..20 if score #g4 zy.tmp matches 0..1 run scoreboard players set #fl zy.tmp 1
scoreboard players set #ein zy.tmp 0
scoreboard players set #eout zy.tmp 0
execute if entity @s[tag=zy.s0] run scoreboard players operation #ein zy.tmp > @s zy.i0
execute if entity @s[tag=zy.s1] run scoreboard players operation #ein zy.tmp > @s zy.i1
execute if entity @s[tag=zy.s4] run scoreboard players operation #ein zy.tmp > @s zy.i4
execute if entity @s[tag=zy.s6] run scoreboard players operation #ein zy.tmp > @s zy.i6
execute if entity @s[tag=zy.s3] run scoreboard players operation #ein zy.tmp > @s zy.i3
execute if entity @s[tag=zy.s1] run scoreboard players operation #eout zy.tmp > @s zy.o1
execute if entity @s[tag=zy.s3] run scoreboard players operation #eout zy.tmp > @s zy.o3
execute if entity @s[tag=zy.s4] run scoreboard players operation #eout zy.tmp > @s zy.o4
execute if entity @s[tag=zy.s5] run scoreboard players operation #eout zy.tmp > @s zy.o5
execute if entity @s[tag=zy.s8] run scoreboard players operation #eout zy.tmp > @s zy.o5
execute if score #ein zy.tmp matches 1.. run scoreboard players set #dir zy.tmp 1
execute if score #eout zy.tmp matches 1.. run scoreboard players set #dir zy.tmp 0
execute if score #ein zy.tmp matches 1.. if score #eout zy.tmp matches 1.. run scoreboard players set #dir zy.tmp 2
# les deux canaux fermés sur un sceau qui les utilise : lien en pause, pas d'impulsion
execute if score #ein zy.tmp matches 0 if score #eout zy.tmp matches 0 unless entity @s[tag=zy.s2] unless entity @s[tag=zy.s7] run scoreboard players set #fl zy.tmp 1
scoreboard players operation #lv zy.tmp = #ein zy.tmp
scoreboard players operation #lv zy.tmp > #eout zy.tmp
execute if score #lv zy.tmp matches 1 run data modify storage zy:m f.s set value "0.70"
execute if score #lv zy.tmp matches 2 run data modify storage zy:m f.s set value "0.85"
execute if score #lv zy.tmp matches 3 run data modify storage zy:m f.s set value "1.00"
execute if score #lv zy.tmp matches 4 run data modify storage zy:m f.s set value "1.15"
