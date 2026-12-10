#> zy:network/blast
#
# Inflige $(d) dégâts de surcharge à @s de la part du ZyoN. Fonction à macro : « damage » n'accepte pas un
# score, alors on passe par un stockage.
#
# Appelée par : zy:network/explode

$damage @s $(d) zy:overload by @a[tag=zy.cur,limit=1]
