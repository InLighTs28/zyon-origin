#> zy:type/life/hit
#
# Inflige la part de blessure. Macro : « damage » prend $(s) depuis le stockage zy:m dec.
#
# Appelée par : zy:type/life/receive, zy:type/life/release

$execute if entity @s[type=player] run return run damage @s $(s) zy:link
$damage @s $(s) zy:link by @a[tag=zy.cur,limit=1]
