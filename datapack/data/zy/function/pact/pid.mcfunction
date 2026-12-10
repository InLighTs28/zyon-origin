#> zy:pact/pid
#
# Identifiant de pacte permanent : zy.id change à chaque mort, le pacte ne doit pas changer.
#
# Appelée par : zy:core/begin
# Scores :
#   zy.id      identifiant du ZyoN. Chaque sceau qu'il pose reçoit le même nombre dans zy.owner.
#   zy.pid     identifiant permanent du pacte : il ne change pas à la mort, contrairement à zy.id.

# id de pacte permanent (zy.id change à chaque mort, le pacte ne doit pas changer)
scoreboard players add #pid zy.pid 1
scoreboard players operation @s zy.pid = #pid zy.pid
