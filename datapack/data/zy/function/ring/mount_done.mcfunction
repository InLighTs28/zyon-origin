#> zy:ring/mount_done
#
# Montage terminé : retire les tags de préparation.
#
# Appelée par : pouvoir emitter, pouvoir place, pouvoir touch, pouvoir touch_through

tag @e[tag=zy.mountme] remove zy.mountme
tag @a[tag=zy.mounthost] remove zy.mounthost
