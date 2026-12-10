## ZyoN 1.0.0-beta.4 · *Multiplayer*

Requires **Origins 1.55.0+** and **Apoli 1.147.0+** (same Apoli version on the client and the server). The **ZyoN - Resources** pack is now optional: the datapack zip carries the resources.

### Limited places
- A server holds at most **3 ZyoN** by default (`/function zy:admin/slots {n:5}` to change it, 0 = no limit). A place is taken when the origin is chosen and freed when it is lost; a player who logs back in keeps theirs. When every place is taken, the plate says so, the origin is cleared and the origin screen opens again.
- `zy:admin/slots_list` lists the holders, `zy:admin/slot_free {name:"Steve"}` frees an absent player's place, `zy:admin/slots_reset` recounts from the ZyoN online.

### Between ZyoN
- **Team network**: two ZyoN bound by a pact share Flux (the richer one feeds the other within 48 blocks) and each can tune the other's seals with the Link Emitter.
- **Interference**: a being sealed by another ZyoN cannot be sealed again without a pact; its owner is warned when someone tries.
- **Hacking** (PvP mode only, `zy:admin/pvp_on`): aim at an enemy bearer with the Emitter and sneak to break in (3 s, 5 s against Firewall). The seal is stolen if you have room for it, cut otherwise; its owner gets an alarm.

### Contracts
- One **network contract** per Minecraft day: hold bearers, siphon Flux or master network events. Paid in Resonance (scales with tier), ×1.5 when done next to a pact partner. `/trigger zy.cfg set 6` shows it.

### Lasting bonds
- The pact window gets a **Lasting bond** button: a non-ZyoN who accepts it slowly gains a share of your Resonance (Luck, then Haste, then Hero of the Village), and your Anchor reaches it from twice as far.

### Other origins
- ZyoN reacts to what a being does, not to its origin name, so modded origins work too: invisible beings are revealed by Perception, teleporters (seen jumping 12+ blocks, or in `#zy:teleporters`) are reached by the Anchor from twice as far, fire-immune beings never get fire from Alteration, gliders keep their flight speed under Momentum.

### The Drift as a boss
- With 2+ ZyoN online, a network event can become **The Drift**: a giant vex with a boss bar that steals up to 3 seals from nearby ZyoN. It only takes real damage when 2+ players hit it within 10 s. Kill it to get the seals back and a Resonance reward; it escapes if left alone. `zy:admin/drift_start` / `drift_end` for tests.

### Emitter profiles
- Three gauge **profiles** (Support, Control, Siphon) in the console's new **Team** tab (`/trigger zy.cfg set 7`): apply one to all your bearers, save the last bearer you tuned into it, or send it to your pact partner. Right-click the network card with the Emitter to cycle profiles.

### Perception · Erase
- Erased beings share one layer: they see, hear, hit, trade with and target each other (an erased mob now goes for an erased player or bearer, two erased ZyoN fight or trade normally). Erased beings were put in a common team, which made them allies, and mobs never target allies: the team is gone. Erased beings also see ZyoN now, as ZyoN already saw them; everything that is not erased still cannot see, hear, touch or hurt them.

### Seal Prints (non-linear progression)
- Tiers no longer pick your seals. **Siphon** and **Life** are there from the start; every other seal is unlocked by its **Print**, in any order:
  - **Relay**: have 2 bearers sealed at once, more than 10 blocks apart.
  - **Momentum**: travel at 8+ blocks/s for 15 s in a row (elytra, horse, boat, minecart, sprinting under Speed).
  - **Alteration**: carry 3 different visible effects at once.
  - **Perception**: kill an invisible or erased being, or spend 60 s (in total) in complete darkness or in an Ancient City.
  - **Transfusion**: let your Life seals heal allied bearers for 40 HP in total.
  - **Anchor**: set foot in the Nether and the End, or travel 30+ blocks with one ender pearl.
- Tiers still give the power (seal slots, range, Flux, multiplier, Pulse, Great Oath). An upgrade that belongs to one seal (Momentum slingshot and lift, Alteration beneficial mode, fire and shatter, Transfusion health and traits, double Anchor, Relay range) needs its tier **and** its Print.
- Plate notification, sound and a `ZYON` advancement for each Print. New **Prints** tab in the console (`/trigger zy.cfg set 8`): what you have and how to get the rest. The wheel skips locked seals, the HUD says "PRINT REQUIRED".
- Existing ZyoN keep the Prints of the seals their tier already gave them. `zy:admin/print_give`, `print_take`, `print_all` for ops.

### More ways to gain Resonance
- **Discoveries**: the first visit of 16 structures (+800: Ancient City, bastion, fortress, monument, End city, mansion, trail ruins, stronghold, trial chambers, temples, outpost, igloo, witch hut, ocean ruins, shipwreck) and 12 rare biomes (+400). Explorer ranks at 3, 10 and 20 discoveries.
- **Support**: Life healing an allied bearer gives 20 Resonance per health point healed; giving your own stats with Transfusion on yourself gives 3 per bearer helped and second.
- The **Siphon wears out** when farmed alone: each minute of continuous siphoning takes 10 % off its Resonance (60 % at most; the Flux it feeds you does not change). Resonance from anything else (events, contracts, discoveries, support) or a minute without siphoning gives it back.

### Augment tree in three branches
- The tree is split like the Emitter profiles: **Support** (Flux Buffer, Reinforced Life Link, Thermal Regulator, Redundancy, Breaker), **Control** (Antenna, Bandwidth or Amplifier, Remote Contact, Persistent Charge, Firewall), **Siphon** (High-Flow Siphon, Signature Jammer, Quick Pulse or Stable Oath). High-Flow and Reinforced Life Link no longer exclude each other.
- One **keystone** at the end of each branch, only one in all: **Vital Echo** (Life healing an ally heals you by a third of it), **Containment Field** (a leashed Momentum bearer slows and weakens unsealed hostiles within 4 blocks), **Overcharge** (surplus Flux charges the Pulse: 10 s faster per 3 Flux, and a second charge when it is ready).
- Points: 2 per tier and 1 per feat as before, plus **1 per Print** and **1 per explorer rank**. The tree is refunded once for everyone when the update loads.

### Aiming through grass and glass
- Every ZyoN aim now passes through see-through blocks (new tag `#zy:see_through`: grass, tall grass, flowers, ferns, bushes, thin snow, carpets, torches, lanterns, glass and stained glass, panes, leaves, fences, gates, bars, ladders, vines, cobwebs, crops, rails...) and still stops on full opaque blocks: the Emitter tuner (gauges, right-click, sneak + wheel), the network card (V), PvP hacking, the shatter aim, the off-hand launcher's packets and Remote Contact.
- Charged hand: right-clicking one of these blocks touches the being behind it (3.5 blocks), since the game itself cannot pick a mob behind tall grass or a pane.

### Origin name
- The origin's name is now plain styled text, **ZyoN** in cyan with a violet "o", instead of a picture made of custom-font glyphs. Origins reuses that name in the **Random** origin list, in `/origin` and in the chat, where the picture showed up as a highlighted navy bar with a broken red and cyan icon. The origin page keeps ZyoN's own name plate behind the name.

### Life on yourself: isolated is now one-way
- With a Life seal on yourself, the **isolated** option (now shown as *send only*) still sends your wounds to your other Life bearers but never makes you take a share of theirs. *Linked* still does both. Receivers never drop below 2 HP.

### Sync drift is now rare
- Drift no longer starts after a fixed 10 s at 0 Sync, so there is no need to refresh seals every few seconds. Once Sync has sat at 0 for 60 s, a roll every 20 s (1 in 6) may start it, about 3 min on average. Any action that raises Sync ends it, and a 3 min grace follows before the next one. The lower-left reticle arc now lights red during a drift instead of counting down.

### Clean origin change
- Losing or swapping the ZyoN origin now clears everything left behind (`zy:origin/cleanup`): other players' pacts, pending requests, lasting bonds and partner links that pointed to you, your tuner, contract, profile and HUD scores, the Momentum and Transfusion speed and stat modifiers, and temporary tags. If you also carry another ZyoN's seal, your bearer state is kept.
- `/trigger zy.cfg` does nothing for a player who is not ZyoN.

### Offset and tilted cameras
- While you aim (charged hand, or Emitter in the main hand), a small cyan dot that only you see marks where the server ray really lands, up to 32 blocks. It keeps aiming readable with shoulder or tilted cameras (Punchy and the like), where the crosshair no longer matches the aim. `/trigger zy.cfg set 9` hides or shows it. No mod is required.

### Performance
- Particles without a target player no longer use `force`: they follow the client's Particles setting (Minimal / Decreased) and the vanilla 32-block range instead of 512 blocks (450 commands).
- Cheaper hot paths: the Emitter check (twice a tick per ZyoN) exits after one test when neither hand holds an Emitter, the teleport watch on sealed players reads the position once instead of three NBT reads a tick, and the duplicate per-second orphan seal sweep is gone (`seal/check_owner` already does it).
- Rings riding their bearer check their link, height and visibility every 5 ticks (staggered) instead of every tick; Life reads each bearer's health once a tick instead of twice; the Momentum tag reset loops over players instead of 10 scans of every entity; the ZyoN glide check reads player NBT only when elytra are worn.

## Also in this version · *Console*

### Perception
- **Erase** now really hides the bearer from mobs: no mob that is not erased itself targets it, and a mob already chasing it gives up. The Invisibility effect on erased mobs is gone (they were already hidden).
- **Reveal on yourself** gives you **true sight**: you see invisible beings see-through within 32 blocks.

### Menus
- **Network console**: `/trigger zy.cfg set 2` (controls), `3` (HUD) or `5` (network) opens a window with three tabs and a HUD on / off button. The **Network** tab shows your Flux, Sync, Resonance, tier, seals and Siphons live. `/trigger zy.cfg set 4` still prints the controls in the chat.
- **Pact window**: when a ZyoN asks to seal another player, that player gets an **Accept / Refuse** window. The chat buttons stay, so closing the window with Esc still lets you answer.
- The controls text no longer mentions the radial console removed in beta.3, and lists the Link Emitter tuner.

### One zip
- The datapack zip now carries the resources too: with Apoli 1.147+, putting it in `datapacks/` is enough. **ZyoN - Resources** is optional and can stay installed: it holds the same files.

### Compatibility
- Needs **Origins 1.55.0+** and **Apoli 1.147.0+**, with the same Apoli version on the client and the server.
