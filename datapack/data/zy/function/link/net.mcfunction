# nothing in sight: network card, only the overload interlock can be set
scoreboard players set @s zy.lct 9
scoreboard players set @s zy.tch 4
scoreboard players set @s zy.tsel 3
scoreboard players operation #v1 zy.tmp = @s zy.ntot
scoreboard players set #v2 zy.tmp 0
scoreboard players operation @s zy.lop = @s zy.p16
scoreboard players set @s zy.lsn 0
function zy:link/digits
function zy:tune/push
