execute unless data storage zy:alt fx[0] run return 0
data modify storage zy:alt e set from storage zy:alt fx[0]
data remove storage zy:alt fx[0]
execute unless data storage zy:alt e{show_particles:0b} run function zy:type/alteration/pick
function zy:type/alteration/each
