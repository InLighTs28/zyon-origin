# right-click with the emitter in the main hand (after link/aim this tick): next gauge; after the last gauge of a seal,
# the next seal of the same bearer (IN > OUT > OPTION > next seal...)
execute unless score @s zy.lcard matches 1.. run return 0
function zy:tune/bits
scoreboard players set #last zy.tmp 1
execute if score #b2 zy.tmp matches 1 run scoreboard players set #last zy.tmp 2
execute if score #b4 zy.tmp matches 1 run scoreboard players set #last zy.tmp 3
execute if score @s zy.tsel >= #last zy.tmp if score @s zy.lsn matches 2.. run return run function zy:tune/next_seal
scoreboard players add @s zy.tsel 1
execute if score @s zy.tsel > #last zy.tmp run scoreboard players set @s zy.tsel 1
function zy:tune/fixsel
playsound zy:ui.tick player @s ~ ~ ~ 0.6 1.25
function zy:tune/push
