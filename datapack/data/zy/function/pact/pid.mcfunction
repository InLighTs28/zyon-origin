# permanent pact id (zy.id changes on every death, the pact must not)
scoreboard players add #pid zy.pid 1
scoreboard players operation @s zy.pid = #pid zy.pid
