#> zy:network/link_cut
#
# Prévient le ZyoN que le lien est coupé (contrecoup et message).
#
# Appelée par : zy:network/link_report

tag @s add zy.cur
function zy:network/backlash
function zy:msg/link_cut
tag @s remove zy.cur
