#> zy:adv/init
#
# Donne les progrès de départ la première fois (tag zy.adv pour ne le faire qu'une fois).
#
# Appelée par : zy:core/init, zy:core/second

tag @s add zy.adv
advancement grant @s only zy:zyon/root
function zy:adv/tiers
