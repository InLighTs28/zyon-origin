#> zy:network/flow_p
#
# Une particule colorée. Macro : la couleur $(r) $(g) $(b) et la taille $(s) viennent du stockage.
#
# Appelée par : zy:network/flow_step

$particle minecraft:dust{color:[$(r),$(g),$(b)],scale:$(s)} ~ ~ ~ 0 0 0 0 1 force @a[tag=zy.cur,limit=1]
