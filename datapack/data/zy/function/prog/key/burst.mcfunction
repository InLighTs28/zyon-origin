#> zy:prog/key/burst
#
# Clef Surcharge : la charge en réserve déclenche l'Impulsion pendant sa recharge.
#
# Appelée par : zy:core/pulse_logic
# Scores :
#   zy.pch     clef Surcharge : 1 quand une charge est en réserve.
#   zy.pulsecd Impulsion : ticks restants avant de pouvoir la relancer.

# la charge en réserve déclenche l'Impulsion pendant sa recharge
scoreboard players set @s zy.pch 0
scoreboard players set @s zy.pulsecd 0
