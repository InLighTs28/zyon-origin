#> zy:link/aim
#
# Le régleur, à chaque tick. Émetteur en main principale = réglage (zy.tmode 1) ; touche V maintenue = lecture
# seule (zy.tmode 2). Lance un rayon depuis les yeux pour trouver le porteur visé, lit ses canaux, calcule
# quelles jauges il possède (zy.tch, un masque : 1 ENTRÉE, 2 SORTIE, 4 OPTION) puis envoie la carte au HUD.
#
# Exécutée en tant que le ZyoN, depuis core/tick.
#
# Appelée par : zy:core/tick, zy:tune/down, zy:tune/next_seal, zy:tune/up
# Scores : zy.tmode, zy.hkp, zy.lcard, zy.con, zy.mtier, zy.lpk, zy.uid, zy.lpu, zy.lsi, zy.lsn, zy.lct,
# zy.lmd et 12 autres (définitions dans docs/GLOSSAIRE.md)

# chaque tick depuis core/tick. Émetteur en main principale = régleur (zy.tmode 1) ; V maintenu = vue en lecture seule (zy.tmode 2).
tag @e[tag=zy.lsel] remove zy.lsel
scoreboard players operation #hkp zy.tmp = @s zy.hkp
scoreboard players set @s zy.hkp 0
scoreboard players set @s zy.lcard 0
function zy:emitter/tier
scoreboard players set @s zy.tmode 0
execute if score @s zy.con matches 1 run scoreboard players set @s zy.tmode 2
execute if score @s zy.mtier matches 1.. run scoreboard players set @s zy.tmode 1
execute if score @s zy.tmode matches 0 run return run function zy:tune/push
function zy:multi/team/tun
# portée en demi-blocs : Émetteur Mk I-IV 12 / 16 / 20 / 24 blocs, vue 32
scoreboard players set #rmax zy.tmp 64
execute if score @s zy.mtier matches 1 run scoreboard players set #rmax zy.tmp 24
execute if score @s zy.mtier matches 2 run scoreboard players set #rmax zy.tmp 32
execute if score @s zy.mtier matches 3 run scoreboard players set #rmax zy.tmp 40
execute if score @s zy.mtier matches 4 run scoreboard players set #rmax zy.tmp 48
scoreboard players set @s zy.lcard 2
scoreboard players set #ray zy.tmp 0
execute anchored eyes positioned ^ ^ ^0.6 run function zy:link/step
execute unless entity @e[tag=zy.lsel,limit=1] run return run function zy:link/net
execute if entity @e[tag=zy.lsel,tag=zy.tunx,limit=1] run return run function zy:multi/hack/aim
scoreboard players set @s zy.lcard 1
scoreboard players set #v1 zy.tmp 0
scoreboard players set #v2 zy.tmp 0
# un nouveau porteur visé commence sur son premier sceau ; zy.lpk = lequel de ses sceaux est affiché
scoreboard players set #u zy.tmp -1
execute store result score #u zy.tmp run scoreboard players get @e[tag=zy.lsel,limit=1] zy.uid
execute unless score @s zy.lpu = #u zy.tmp run scoreboard players set @s zy.lpk 0
scoreboard players operation @s zy.lpu = #u zy.tmp
scoreboard players operation #pk zy.tmp = @s zy.lpk
execute as @e[tag=zy.lsel,limit=1] run function zy:link/read
scoreboard players operation @s zy.lpk = #pk zy.tmp
scoreboard players operation @s zy.lsi = #li zy.tmp
scoreboard players operation @s zy.lsn = #ln zy.tmp
scoreboard players operation @s zy.lct = #lt zy.tmp
scoreboard players operation @s zy.lmd = #lm zy.tmp
execute as @e[tag=zy.lsel,limit=1] run function zy:link/ld
scoreboard players operation @s zy.tin = @e[tag=zy.lsel,limit=1] zy.lin
scoreboard players operation @s zy.tout = @e[tag=zy.lsel,limit=1] zy.lout
scoreboard players set @s zy.tch 0
execute if score @s zy.lct matches 0 run scoreboard players add @s zy.tch 1
execute if score @s zy.lct matches 1 run scoreboard players add @s zy.tch 1
execute if score @s zy.lct matches 3 run scoreboard players add @s zy.tch 1
execute if score @s zy.lct matches 4 run scoreboard players add @s zy.tch 1
execute if score @s zy.lct matches 6 run scoreboard players add @s zy.tch 1
execute if score @s zy.lct matches 1 run scoreboard players add @s zy.tch 2
execute if score @s zy.lct matches 3 run scoreboard players add @s zy.tch 2
execute if score @s zy.lct matches 4 run scoreboard players add @s zy.tch 2
execute if score @s zy.lct matches 5 run scoreboard players add @s zy.tch 2
execute if score @s zy.lct matches 8 run scoreboard players add @s zy.tch 2
execute if score @s zy.lct matches 1 run scoreboard players add @s zy.tch 4
execute if score @s zy.lct matches 2 run scoreboard players add @s zy.tch 4
execute if score @s zy.lct matches 3 run scoreboard players add @s zy.tch 4
execute if score @s zy.lct matches 4 run scoreboard players add @s zy.tch 4
execute if score @s zy.lct matches 5 run scoreboard players add @s zy.tch 4
execute if score @s zy.lct matches 6 run scoreboard players add @s zy.tch 4
execute if score @s zy.lct matches 7 run scoreboard players add @s zy.tch 4
execute if score @s zy.lct matches 8 run scoreboard players add @s zy.tch 4
# porteur du partenaire : ses jauges oui, tes options valables pour tout le réseau (Vie, Relais, Altération, Ancre) non
execute if entity @e[tag=zy.lsel,tag=zy.tunm,limit=1] if score @s zy.lct matches 1..2 run scoreboard players remove @s zy.tch 4
execute if entity @e[tag=zy.lsel,tag=zy.tunm,limit=1] if score @s zy.lct matches 4 run scoreboard players remove @s zy.tch 4
execute if entity @e[tag=zy.lsel,tag=zy.tunm,limit=1] if score @s zy.lct matches 7 run scoreboard players remove @s zy.tch 4
execute if entity @e[tag=zy.lsel,tag=zy.tunm,limit=1] at @e[tag=zy.lsel,limit=1] run particle minecraft:dust{color:[0.4,0.9,0.45],scale:0.8} ~ ~0.1 ~ 0.45 0 0.45 0 3 force @s
scoreboard players set @s zy.lop 0
execute if score @s zy.lct matches 1 run scoreboard players operation @s zy.lop = @s zy.p3
execute if score @s zy.lct matches 2 run scoreboard players operation @s zy.lop = @s zy.p12
execute if score @s zy.lct matches 4 run scoreboard players operation @s zy.lop = @s zy.p6
execute if score @s zy.lct matches 7 run scoreboard players operation @s zy.lop = @s zy.p15
execute if score @s zy.lct matches 3 run scoreboard players operation @s zy.lop = @e[tag=zy.lsel,limit=1] zy.mm
execute if score @s zy.lct matches 6 run scoreboard players operation @s zy.lop = @e[tag=zy.lsel,limit=1] zy.xs
execute if score @s zy.lct matches 8 run scoreboard players set @s zy.lop 1
function zy:tune/fixsel
function zy:link/digits
execute if score #g4 zy.tmp matches 0 at @e[tag=zy.lsel,limit=1] run particle minecraft:dust{color:[1.0,1.0,1.0],scale:0.8} ~ ~0.1 ~ 0.45 0 0.45 0 6 force @s
function zy:tune/push
