function zy:core/init
function zy:rcon/defaults
execute store result score @s zy.evcd run random value 1200..2400
scoreboard players set @s zy.sync 50
scoreboard players set @s zy.spgiven 0
scoreboard players set @s zy.sppend 0
function zy:core/stats
function zy:hud/update
tag @s add zy.cur
function zy:msg/boot
tag @s remove zy.cur
function zy:cfg/hud_guide
execute store result score @s zy.sigt run random value 90..150
