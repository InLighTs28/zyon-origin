execute as @e[tag=zy.owned,tag=zy.evcasc] run function zy:ev/clear
scoreboard players remove @a[tag=zy.cur,limit=1] zy.sync 15
function zy:network/backlash
function zy:msg/casc_fail
