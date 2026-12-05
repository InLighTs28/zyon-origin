# every tick from core/tick. Emitter in the main hand = tuner (zy.tmode 1); V held = read-only view (zy.tmode 2).
tag @e[tag=zy.lsel] remove zy.lsel
scoreboard players set @s zy.lcard 0
function zy:emitter/tier
scoreboard players set @s zy.tmode 0
execute if score @s zy.con matches 1 run scoreboard players set @s zy.tmode 2
execute if score @s zy.mtier matches 1.. run scoreboard players set @s zy.tmode 1
execute if score @s zy.tmode matches 0 run return run function zy:tune/push
# reach in half-blocks: emitter Mk I-IV 12 / 16 / 20 / 24 blocks, view 32
scoreboard players set #rmax zy.tmp 64
execute if score @s zy.mtier matches 1 run scoreboard players set #rmax zy.tmp 24
execute if score @s zy.mtier matches 2 run scoreboard players set #rmax zy.tmp 32
execute if score @s zy.mtier matches 3 run scoreboard players set #rmax zy.tmp 40
execute if score @s zy.mtier matches 4 run scoreboard players set #rmax zy.tmp 48
scoreboard players set @s zy.lcard 2
scoreboard players set #ray zy.tmp 0
execute anchored eyes positioned ^ ^ ^0.6 run function zy:link/step
execute unless entity @e[tag=zy.lsel,limit=1] run return run function zy:link/net
scoreboard players set @s zy.lcard 1
scoreboard players set #v1 zy.tmp 0
scoreboard players set #v2 zy.tmp 0
# a new bearer in sight starts on its first seal; zy.lpk = which of its seals is shown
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
