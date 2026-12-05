# as a Siphon source: #g = Flux it gives this second (tenths of a hunger point), fatigue included; #fat = fatigue %
scoreboard players set #g zy.tmp 3
execute if entity @s[type=#zy:hostile] run scoreboard players set #g zy.tmp 5
execute unless entity @s[type=player] if score #g zy.tmp matches ..4 store success score #atk zy.tmp run attribute @s minecraft:generic.attack_damage base get
execute unless entity @s[type=player] if score #g zy.tmp matches ..4 if score #atk zy.tmp matches 1 run scoreboard players set #g zy.tmp 5
execute if entity @s[type=#zy:colossus] run scoreboard players set #g zy.tmp 10
execute store result score #mhp zy.tmp run attribute @s minecraft:generic.max_health get
execute unless entity @s[type=player] if score #mhp zy.tmp matches 100.. run scoreboard players set #g zy.tmp 10
execute if entity @s[type=player] run scoreboard players set #g zy.tmp 5
# capacity before full fatigue: 6 Flux for a calm being, 15 for a dangerous one, a colossus or a player
scoreboard players set #cap zy.tmp 60
execute if score #g zy.tmp matches 5.. run scoreboard players set #cap zy.tmp 150
scoreboard players operation #g zy.tmp *= @a[tag=zy.cur,limit=1] zy.mul
scoreboard players operation #g zy.tmp *= @s zy.eff
scoreboard players operation #g zy.tmp /= #100 zy.tmp
execute if score @a[tag=zy.cur,limit=1] zy.a8 matches 1 run scoreboard players operation #g zy.tmp *= #k5 zy.tmp
execute if score @a[tag=zy.cur,limit=1] zy.a8 matches 1 run scoreboard players operation #g zy.tmp /= #k4 zy.tmp
scoreboard players operation #g zy.tmp *= @s zy.i0
scoreboard players operation #g zy.tmp /= #k4 zy.tmp
# fatigue: yield x (100 - 3/4 of the fatigue %), so a worn-out source still gives a quarter
scoreboard players operation #fat zy.tmp = @s zy.given
scoreboard players operation #fat zy.tmp *= #100 zy.tmp
scoreboard players operation #fat zy.tmp /= #cap zy.tmp
execute if score #fat zy.tmp matches 101.. run scoreboard players set #fat zy.tmp 100
execute if score #fat zy.tmp matches ..-1 run scoreboard players set #fat zy.tmp 0
scoreboard players set #yf zy.tmp 400
scoreboard players operation #yf zy.tmp -= #fat zy.tmp
scoreboard players operation #yf zy.tmp -= #fat zy.tmp
scoreboard players operation #yf zy.tmp -= #fat zy.tmp
scoreboard players operation #g zy.tmp *= #yf zy.tmp
# x mul (tenths) x yield (/400) -> tenths of a hunger point
scoreboard players set #k zy.tmp 4000
scoreboard players operation #g zy.tmp /= #k zy.tmp
