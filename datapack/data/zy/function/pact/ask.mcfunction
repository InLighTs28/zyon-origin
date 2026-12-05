# as the ZyoN: the target player has not accepted a pact with you
function zy:msg/no_consent
execute store result score #gt zy.tmp run time query gametime
scoreboard players operation #pp zy.tmp = @s zy.pid
execute as @e[tag=zy.tgt,type=player,limit=1] at @s run function zy:pact/ask_target
