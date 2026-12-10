#> zy:core/signature_lock
#
# Le monstre choisi prend un dégât symbolique de la part du ZyoN : il le prend pour cible.
#
# Exécutée en tant que le monstre choisi.
#
# Appelée par : zy:core/signature

damage @s 0.01 minecraft:generic by @a[tag=zy.cur,limit=1]
particle minecraft:dust{color:[1.0,0.3,0.3],scale:1.0} ~ ~2.2 ~ 0.1 0.3 0.1 0 10 normal
function zy:msg/signature
