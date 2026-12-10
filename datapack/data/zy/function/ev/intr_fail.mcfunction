#> zy:ev/intr_fail
#
# Intrusion réussie : Wither, contrecoup, et le sceau du porteur tombe.
#
# Appelée par : zy:ev/tick

function zy:ev/clear
function zy:msg/intr_fail
effect give @a[tag=zy.cur,limit=1] minecraft:wither 4 0 true
function zy:network/backlash
function zy:seal/clear
