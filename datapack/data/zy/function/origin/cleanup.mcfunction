#> zy:origin/cleanup
#
# Nettoyage complet quand l'origine est retirée ou remplacée (appelé à la fin de origin/wipe) : coupe les
# liens que les autres joueurs gardaient vers ce ZyoN (pacte, demande en attente, lien durable, partenaire),
# remet à zéro ses scores d'opérateur, retire ses modificateurs d'Élan / Transfusion et ses tags temporaires.
# S'il est lui-même porteur d'un autre ZyoN (tag zy.m), ses scores de porteur sont gardés.
#
# Appelée par : zy:origin/wipe
# Scores : zy.pid, zy.trust, zy.req, zy.lbo, zy.lbl, zy.lres, zy.mate, zy.mid, zy.ctd, zy.ctday, zy.ctp,
# zy.fsh et 104 autres (définitions dans docs/GLOSSAIRE.md)

# liens des autres joueurs qui pointent vers ce ZyoN (pacte, demande en attente, lien durable, partenaire)
execute if score @s zy.pid matches 1.. run scoreboard players operation #cp zy.tmp = @s zy.pid
execute if score @s zy.pid matches 1.. as @a if score @s zy.trust = #cp zy.tmp run scoreboard players reset @s zy.trust
execute if score @s zy.pid matches 1.. as @a if score @s zy.req = #cp zy.tmp run scoreboard players reset @s zy.req
execute if score @s zy.pid matches 1.. as @a if score @s zy.lbo = #cp zy.tmp run scoreboard players reset @s zy.lbl
execute if score @s zy.pid matches 1.. as @a if score @s zy.lbo = #cp zy.tmp run scoreboard players reset @s zy.lres
execute if score @s zy.pid matches 1.. as @a if score @s zy.lbo = #cp zy.tmp run scoreboard players reset @s zy.lbo
execute if score @s zy.pid matches 1.. as @a if score @s zy.mate = #cp zy.tmp run scoreboard players reset @s zy.mid
execute if score @s zy.pid matches 1.. as @a if score @s zy.mate = #cp zy.tmp run scoreboard players reset @s zy.mate
scoreboard players reset @s zy.pid
# les scores d'opérateur du joueur
scoreboard players reset @s zy.ctd
scoreboard players reset @s zy.ctday
scoreboard players reset @s zy.ctp
scoreboard players reset @s zy.fsh
scoreboard players reset @s zy.gld
scoreboard players reset @s zy.hkp
scoreboard players reset @s zy.hku
scoreboard players reset @s zy.la0
scoreboard players reset @s zy.la1
scoreboard players reset @s zy.la2
scoreboard players reset @s zy.lb0
scoreboard players reset @s zy.lb1
scoreboard players reset @s zy.lb2
scoreboard players reset @s zy.lcard
scoreboard players reset @s zy.lci
scoreboard players reset @s zy.lco
scoreboard players reset @s zy.lct
scoreboard players reset @s zy.lheal
scoreboard players reset @s zy.lmd
scoreboard players reset @s zy.lop
scoreboard players reset @s zy.lpk
scoreboard players reset @s zy.lpu
scoreboard players reset @s zy.lsi
scoreboard players reset @s zy.lsn
scoreboard players reset @s zy.mate
scoreboard players reset @s zy.mid
scoreboard players reset @s zy.mgp
scoreboard players reset @s zy.mpage
scoreboard players reset @s zy.mprev
scoreboard players reset @s zy.mtier
scoreboard players reset @s zy.mva
scoreboard players reset @s zy.mvb
scoreboard players reset @s zy.mvh
scoreboard players reset @s zy.mvm
scoreboard players reset @s zy.mvs
scoreboard players reset @s zy.nage
scoreboard players reset @s zy.nlast
scoreboard players reset @s zy.ovf
scoreboard players reset @s zy.prof
scoreboard players reset @s zy.qplt
scoreboard players reset @s zy.qplw
scoreboard players reset @s zy.qringa
scoreboard players reset @s zy.qringe
scoreboard players reset @s zy.qringm
scoreboard players reset @s zy.qtla
scoreboard players reset @s zy.qtle
scoreboard players reset @s zy.qtlm
scoreboard players reset @s zy.qtune
scoreboard players reset @s zy.rtg
scoreboard players reset @s zy.sling
scoreboard players reset @s zy.stol
scoreboard players reset @s zy.tch
scoreboard players reset @s zy.tin
scoreboard players reset @s zy.tmode
scoreboard players reset @s zy.tout
scoreboard players reset @s zy.tsel
scoreboard players reset @s zy.drf
scoreboard players reset @s zy.dcd
scoreboard players reset @s zy.dtm
scoreboard players reset @s zy.adot
scoreboard players reset @s zy.pf10
scoreboard players reset @s zy.pf11
scoreboard players reset @s zy.pf12
scoreboard players reset @s zy.pf13
scoreboard players reset @s zy.pf14
scoreboard players reset @s zy.pf15
scoreboard players reset @s zy.pf16
scoreboard players reset @s zy.pf17
scoreboard players reset @s zy.pf18
scoreboard players reset @s zy.pf20
scoreboard players reset @s zy.pf21
scoreboard players reset @s zy.pf22
scoreboard players reset @s zy.pf23
scoreboard players reset @s zy.pf24
scoreboard players reset @s zy.pf25
scoreboard players reset @s zy.pf26
scoreboard players reset @s zy.pf27
scoreboard players reset @s zy.pf28
scoreboard players reset @s zy.pf30
scoreboard players reset @s zy.pf31
scoreboard players reset @s zy.pf32
scoreboard players reset @s zy.pf33
scoreboard players reset @s zy.pf34
scoreboard players reset @s zy.pf35
scoreboard players reset @s zy.pf36
scoreboard players reset @s zy.pf37
scoreboard players reset @s zy.pf38
# un joueur que personne n'a scellé : ses scores et modificateurs de porteur aussi
execute unless entity @s[tag=zy.m] run scoreboard players reset @s zy.i0
execute unless entity @s[tag=zy.m] run scoreboard players reset @s zy.i1
execute unless entity @s[tag=zy.m] run scoreboard players reset @s zy.o1
execute unless entity @s[tag=zy.m] run scoreboard players reset @s zy.i3
execute unless entity @s[tag=zy.m] run scoreboard players reset @s zy.o3
execute unless entity @s[tag=zy.m] run scoreboard players reset @s zy.i4
execute unless entity @s[tag=zy.m] run scoreboard players reset @s zy.o4
execute unless entity @s[tag=zy.m] run scoreboard players reset @s zy.o5
execute unless entity @s[tag=zy.m] run scoreboard players reset @s zy.i6
execute unless entity @s[tag=zy.m] run scoreboard players reset @s zy.mm
execute unless entity @s[tag=zy.m] run scoreboard players reset @s zy.xs
execute unless entity @s[tag=zy.m] run scoreboard players reset @s zy.xg
execute unless entity @s[tag=zy.m] run scoreboard players reset @s zy.mg
execute unless entity @s[tag=zy.m] run scoreboard players reset @s zy.lin
execute unless entity @s[tag=zy.m] run scoreboard players reset @s zy.lout
execute unless entity @s[tag=zy.m] run scoreboard players reset @s zy.tpk
execute unless entity @s[tag=zy.m] run scoreboard players reset @s zy.tpt
execute unless entity @s[tag=zy.m] run scoreboard players reset @s zy.tpx
execute unless entity @s[tag=zy.m] run scoreboard players reset @s zy.tpy
execute unless entity @s[tag=zy.m] run scoreboard players reset @s zy.tpz
execute unless entity @s[tag=zy.m] run scoreboard players reset @s zy.rvt
execute unless entity @s[tag=zy.m] run scoreboard players reset @s zy.leave
execute unless entity @s[tag=zy.m] run scoreboard players reset @s zy.evp
execute unless entity @s[tag=zy.m] run attribute @s minecraft:generic.armor modifier remove zy:tx_armor
execute unless entity @s[tag=zy.m] run attribute @s minecraft:generic.attack_damage modifier remove zy:tx_attack
execute unless entity @s[tag=zy.m] run attribute @s minecraft:generic.max_health modifier remove zy:tx_health
execute unless entity @s[tag=zy.m] run attribute @s minecraft:generic.movement_speed modifier remove zy:momentum_drain
attribute @s minecraft:generic.movement_speed modifier remove zy:momentum_gain
# tags temporaires
tag @s remove zy.bfight
tag @s remove zy.bme
tag @s remove zy.ctm
tag @s remove zy.far
tag @s remove zy.fxt
tag @s remove zy.mfx
tag @s remove zy.mountme
tag @s remove zy.pcand
tag @s remove zy.pme
tag @s remove zy.pactme
tag @s remove zy.rcs
tag @s remove zy.slingme
tag @s remove zy.lsel
tag @s remove zy.tun
tag @s remove zy.trn
tag @s remove zy.viapkt
tag @s remove zy.viarel
tag @s remove zy.fxp0
tag @s remove zy.fxp1
tag @s remove zy.fxp2
tag @s remove zy.fxp3
tag @s remove zy.fxp4
tag @s remove zy.fxp5
tag @s remove zy.fxp6
tag @s remove zy.fxp7
tag @s remove zy.fxp8
tag @s remove zy.hb1
tag @s remove zy.hb2
tag @s remove zy.hb4
tag @s remove zy.hb8
tag @s remove zy.hb16
tag @s remove zy.hb32
tag @s remove zy.hb64
tag @s remove zy.hb128
title @s actionbar ""
