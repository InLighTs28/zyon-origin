#> zy:multi/ct/status
#
# /trigger zy.cfg set 6 : affiche le contrat du jour et sa progression.
#
# Appelée par : zy:cfg/run
# Scores :
#   zy.cfg     /trigger de la console. Sert aussi aux réglages du serveur sur des joueurs factices (#pvp…).
#   zy.ct      contrats et boss : réglages globaux sur des joueurs factices (#ctype, #cday, #bst…).
#   zy.ctp     contrat du jour : progression du joueur.
#   zy.ctd     contrat du jour : 1 quand il est rempli.

# /trigger zy.cfg set 6
execute if score #ctype zy.ct matches 1 run tellraw @s ["", {"translate": "zy.mp.ct.t1", "fallback": "◆ Today's network contract: keep %s bearers linked for %s min (in total).", "color": "#5ae6ff", "with": [{"score": {"name": "#cn", "objective": "zy.ct"}}, {"score": {"name": "#cmin", "objective": "zy.ct"}}]}]
execute if score #ctype zy.ct matches 2 run tellraw @s ["", {"translate": "zy.mp.ct.t2", "fallback": "◆ Today's network contract: siphon %s Flux.", "color": "#5ae6ff", "with": [{"score": {"name": "#cflux", "objective": "zy.ct"}}]}]
execute if score #ctype zy.ct matches 3 run tellraw @s ["", {"translate": "zy.mp.ct.t3", "fallback": "◆ Today's network contract: master %s network events.", "color": "#5ae6ff", "with": [{"score": {"name": "#cn", "objective": "zy.ct"}}]}]
function zy:multi/ct/rew
tellraw @s ["", {"translate": "zy.mp.ct.reward", "fallback": "   Reward: %s Resonance, +50 % if your pact partner is with you (48 blocks).", "color": "gray", "with": [{"score": {"name": "#rw", "objective": "zy.tmp"}}]}]
scoreboard players operation #pv zy.tmp = @s zy.ctp
scoreboard players operation #pg zy.tmp = #cgoal zy.ct
execute if score #ctype zy.ct matches 1 run scoreboard players operation #pv zy.tmp /= #60 zy.tmp
execute if score #ctype zy.ct matches 1 run scoreboard players operation #pg zy.tmp /= #60 zy.tmp
execute if score #ctype zy.ct matches 2 run scoreboard players operation #pv zy.tmp /= #10 zy.tmp
execute if score #ctype zy.ct matches 2 run scoreboard players operation #pg zy.tmp /= #10 zy.tmp
execute unless score @s zy.ctd matches 1 run tellraw @s ["", {"translate": "zy.mp.ct.prog", "fallback": "   Progress: %s / %s", "color": "gray", "with": [{"score": {"name": "#pv", "objective": "zy.tmp"}}, {"score": {"name": "#pg", "objective": "zy.tmp"}}]}]
execute if score @s zy.ctd matches 1 run tellraw @s ["", {"translate": "zy.mp.ct.done", "fallback": "   Already fulfilled today.", "color": "#60dc60"}]
