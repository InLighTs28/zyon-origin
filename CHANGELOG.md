# Changelog

All notable changes to **ZyoN** (datapack) and **ZyoN - Resources** (resource pack).
Both packs share the same version number and must be used together.

Format: one section per version, newest first. `DP` = datapack, `RP` = resource pack.

---

## [1.0.0-beta.8] - 2027-01-02 · *Open Circuit*

### Links that work from the first second
- **DP** **Siphon and Life links were born closed.** A new link started with its gauges at 0 %, so nothing flowed until it was tuned with a Link Emitter. Every new link now opens at 100 %.
- **DP** Life and Siphon were checked on every vanilla mob. Modded monsters are now recognised by their ability to attack: Perception reveals them instead of hiding them, and they count as hostile everywhere.
- **DP** A sealed mob no longer despawns while it is linked.

### Distance
- **DP** **Links reach much further**: 16 to 64 blocks depending on your tier (was 8 to 24). The antenna augment adds 8 blocks.
- **DP** A link now has a **tension**: the further the bearer, the weaker the signal, and the harder it breaks.
- **DP** Longer reach for the Link Emitter, for remote contact (10 blocks) and for aimed shatter (96 blocks).
- **DP** The first stage of the Relay Print can now be done at low tiers.

### Shatter
- **DP** **Every seal has its own shatter effect**: last gulp, stored wounds, electric discharge, lift and slingshot, toxic cloud, exposure, kept bonuses, recall. A stretched link hits harder.

### Clearer
- **DP** Padlocks leave the dial the moment a seal is unlocked.
- **DP** Resonance is introduced once in chat, and a new badge says what it is and what feeds it.
- **DP** The key of the Link View is announced with your real binding (Origins leaves it unbound by default).
- **DP** The pact message shows once per network instead of at every seal.

### Servers and large modpacks
- **DP** A starving network still hurts, but it no longer kills you: it stops at 2 hearts.
- **DP** Far fewer heavy reads of player data, which cost a lot when a modpack has thousands of recipes.
- **DP** On servers with PvP off, wounds shared by Life now really reach players.
- **DP** A lag spike is no longer taken for a teleport.

---

## [1.0.0-beta.7] - 2027-01-02 · *Journey*

### Progression follows your adventure
- **DP / RP** Siphon and Life still answer from the start. The six other seals now wake in **three stages each**, done in order along your journey. The console (`/trigger zy.cfg set 8`) gives a riddle first and only reveals the next stage once the previous one is done.
- **DP / RP** **Your tier follows the world.** Resonance stops just below the next tier until you reach a milestone of the Minecraft adventure. A riddle points the way, and a notification tells you when the network opens again. Resonance earned above the ceiling is lost.
- **DP / RP** A stage done while your tier is too low for your next Print does not count.
- **DP / RP** Existing ZyoN keep their tier and the seals they already have.
- **DP / RP** The seal badges and hints no longer spell everything out: the rest is yours to find.

### Origin screen
- **RP** The red and black frame is back on the ZyoN page (it was lost in beta.5), with a single clean title bar. The icon in the Origins grid stays small.

### Pack
- **DP** One pack for data and resources: `data/` and `assets/` live in the same folder, and `pack.mcmeta` is valid for both. ZyoN - Resources stays optional (built from the same `assets/`).
- **DP** `/function zy:admin/adventure_all`: opens every milestone for yourself, to test the high tiers.

---

## [1.0.0-beta.6] - 2026-12-11 · *Whisper*

### Origin screen
- **DP / RP** The origin description no longer reads like a spec sheet: the ROLE / TYPE / THREAT lines are gone and the text now hints instead of explaining (English and French). The badges stay the place for clear, short information.

---

## [1.0.0-beta.5] - 2026-12-11 · *Clean grid*

### Origin screen
- **RP** The ZyoN icon is now a plain 16 px icon (the animated emblem). It used to be an old leftover model that drew the whole neon page frame, four times larger and shifted, wherever the icon appeared: in the Origins 1.55 grid it covered the bottom-left of the screen with an empty ZyoN frame, in the mod as well as with the datapack and resource pack. The ZyoN page keeps its own frame (Origins `custom_gui`).

---

## [1.0.0-beta.4] - 2026-12-10 · *Multiplayer*

### Limited places
- **DP** A server holds at most **3 ZyoN** by default (`/function zy:admin/slots {n:5}` to change it, 0 = no limit). A place is taken when the origin is chosen and freed when it is lost; a player who logs back in keeps theirs. When every place is taken, the plate says so, the origin is cleared and the origin screen opens again.
- **DP** `zy:admin/slots_list` lists the holders, `zy:admin/slot_free {name:"Steve"}` frees an absent player's place, `zy:admin/slots_reset` recounts from the ZyoN online.

### Between ZyoN
- **DP** **Team network**: two ZyoN bound by a pact share Flux (the richer one feeds the other within 48 blocks) and each can tune the other's seals with the Link Emitter.
- **DP** **Interference**: a being sealed by another ZyoN cannot be sealed again without a pact; its owner is warned when someone tries.
- **DP** **Hacking** (PvP mode only, `zy:admin/pvp_on`): aim at an enemy bearer with the Emitter and sneak to break in (3 s, 5 s against Firewall). The seal is stolen if you have room for it, cut otherwise; its owner gets an alarm.

### Contracts
- **DP** One **network contract** per Minecraft day: hold bearers, siphon Flux or master network events. Paid in Resonance (scales with tier), ×1.5 when done next to a pact partner. `/trigger zy.cfg set 6` shows it.

### Lasting bonds
- **DP RP** The pact window gets a **Lasting bond** button: a non-ZyoN who accepts it slowly gains a share of your Resonance (Luck, then Haste, then Hero of the Village), and your Anchor reaches it from twice as far.

### Other origins
- **DP** ZyoN reacts to what a being does, not to its origin name, so modded origins work too: invisible beings are revealed by Perception, teleporters (seen jumping 12+ blocks, or in `#zy:teleporters`) are reached by the Anchor from twice as far, fire-immune beings never get fire from Alteration, gliders keep their flight speed under Momentum.

### The Drift as a boss
- **DP** With 2+ ZyoN online, a network event can become **The Drift**: a giant vex with a boss bar that steals up to 3 seals from nearby ZyoN. It only takes real damage when 2+ players hit it within 10 s. Kill it to get the seals back and a Resonance reward; it escapes if left alone. `zy:admin/drift_start` / `drift_end` for tests.

### Emitter profiles
- **DP RP** Three gauge **profiles** (Support, Control, Siphon) in the console's new **Team** tab (`/trigger zy.cfg set 7`): apply one to all your bearers, save the last bearer you tuned into it, or send it to your pact partner. Right-click the network card with the Emitter to cycle profiles.

### Perception · Erase
- **DP** Erased beings share one layer: they see, hear, hit, trade with and target each other (an erased mob now goes for an erased player or bearer, two erased ZyoN fight or trade normally). Erased beings were put in a common team, which made them allies, and mobs never target allies: the team is gone. Erased beings also see ZyoN now, as ZyoN already saw them; everything that is not erased still cannot see, hear, touch or hurt them.

### Seal Prints (non-linear progression)
- **DP RP** Tiers no longer pick your seals. **Siphon** and **Life** are there from the start; every other seal is unlocked by its **Print**, in any order:
  - **Relay**: have 2 bearers sealed at once, more than 10 blocks apart.
  - **Momentum**: travel at 8+ blocks/s for 15 s in a row (elytra, horse, boat, minecart, sprinting under Speed).
  - **Alteration**: carry 3 different visible effects at once.
  - **Perception**: kill an invisible or erased being, or spend 60 s (in total) in complete darkness or in an Ancient City.
  - **Transfusion**: let your Life seals heal allied bearers for 40 HP in total.
  - **Anchor**: set foot in the Nether and the End, or travel 30+ blocks with one ender pearl.
- **DP** Tiers still give the power (seal slots, range, Flux, multiplier, Pulse, Great Oath). An upgrade that belongs to one seal (Momentum slingshot and lift, Alteration beneficial mode, fire and shatter, Transfusion health and traits, double Anchor, Relay range) needs its tier **and** its Print.
- **DP RP** Plate notification, sound and a `ZYON` advancement for each Print. New **Prints** tab in the console (`/trigger zy.cfg set 8`): what you have and how to get the rest. The wheel skips locked seals, the HUD says "PRINT REQUIRED".
- **DP** Existing ZyoN keep the Prints of the seals their tier already gave them. `zy:admin/print_give`, `print_take`, `print_all` for ops.

### More ways to gain Resonance
- **DP** **Discoveries**: the first visit of 16 structures (+800: Ancient City, bastion, fortress, monument, End city, mansion, trail ruins, stronghold, trial chambers, temples, outpost, igloo, witch hut, ocean ruins, shipwreck) and 12 rare biomes (+400). Explorer ranks at 3, 10 and 20 discoveries.
- **DP** **Support**: Life healing an allied bearer gives 20 Resonance per health point healed; giving your own stats with Transfusion on yourself gives 3 per bearer helped and second.
- **DP** The **Siphon wears out** when farmed alone: each minute of continuous siphoning takes 10 % off its Resonance (60 % at most; the Flux it feeds you does not change). Resonance from anything else (events, contracts, discoveries, support) or a minute without siphoning gives it back.

### Augment tree in three branches
- **DP RP** The tree is split like the Emitter profiles: **Support** (Flux Buffer, Reinforced Life Link, Thermal Regulator, Redundancy, Breaker), **Control** (Antenna, Bandwidth or Amplifier, Remote Contact, Persistent Charge, Firewall), **Siphon** (High-Flow Siphon, Signature Jammer, Quick Pulse or Stable Oath). High-Flow and Reinforced Life Link no longer exclude each other.
- **DP RP** One **keystone** at the end of each branch, only one in all: **Vital Echo** (Life healing an ally heals you by a third of it), **Containment Field** (a leashed Momentum bearer slows and weakens unsealed hostiles within 4 blocks), **Overcharge** (surplus Flux charges the Pulse: 10 s faster per 3 Flux, and a second charge when it is ready).
- **DP** Points: 2 per tier and 1 per feat as before, plus **1 per Print** and **1 per explorer rank**. The tree is refunded once for everyone when the update loads.

### Aiming through grass and glass
- **DP** Every ZyoN aim now passes through see-through blocks (new tag `#zy:see_through`: grass, tall grass, flowers, ferns, bushes, thin snow, carpets, torches, lanterns, glass and stained glass, panes, leaves, fences, gates, bars, ladders, vines, cobwebs, crops, rails...) and still stops on full opaque blocks: the Emitter tuner (gauges, right-click, sneak + wheel), the network card (V), PvP hacking, the shatter aim, the off-hand launcher's packets and Remote Contact.
- **DP** Charged hand: right-clicking one of these blocks touches the being behind it (3.5 blocks), since the game itself cannot pick a mob behind tall grass or a pane.

### Origin name
- **DP** The origin's name is now plain styled text, **ZyoN** in cyan with a violet "o", instead of a picture made of custom-font glyphs. Origins reuses that name in the **Random** origin list, in `/origin` and in the chat, where the picture showed up as a highlighted navy bar with a broken red and cyan icon. The origin page keeps ZyoN's own name plate behind the name.

### Life on yourself: isolated is now one-way
- **DP RP** With a Life seal on yourself, the **isolated** option (now shown as *send only*) still sends your wounds to your other Life bearers but never makes you take a share of theirs. *Linked* still does both. Receivers never drop below 2 HP.

### Sync drift is now rare
- **DP** Drift no longer starts after a fixed 10 s at 0 Sync, so there is no need to refresh seals every few seconds. Once Sync has sat at 0 for 60 s, a roll every 20 s (1 in 6) may start it, about 3 min on average. Any action that raises Sync ends it, and a 3 min grace follows before the next one. The lower-left reticle arc now lights red during a drift instead of counting down.

### Clean origin change
- **DP** Losing or swapping the ZyoN origin now clears everything left behind (`zy:origin/cleanup`): other players' pacts, pending requests, lasting bonds and partner links that pointed to you, your tuner, contract, profile and HUD scores, the Momentum and Transfusion speed and stat modifiers, and temporary tags. If you also carry another ZyoN's seal, your bearer state is kept.
- **DP** `/trigger zy.cfg` does nothing for a player who is not ZyoN.

### Offset and tilted cameras
- **DP** While you aim (charged hand, or Emitter in the main hand), a small cyan dot that only you see marks where the server ray really lands, up to 32 blocks. It keeps aiming readable with shoulder or tilted cameras (Punchy and the like), where the crosshair no longer matches the aim. `/trigger zy.cfg set 9` hides or shows it. No mod is required.

### Performance
- **DP** Particles without a target player no longer use `force`: they follow the client's Particles setting (Minimal / Decreased) and the vanilla 32-block range instead of 512 blocks (450 commands).
- **DP** Cheaper hot paths: the Emitter check (twice a tick per ZyoN) exits after one test when neither hand holds an Emitter, the teleport watch on sealed players reads the position once instead of three NBT reads a tick, and the duplicate per-second orphan seal sweep is gone (`seal/check_owner` already does it).
- **DP** Rings riding their bearer check their link, height and visibility every 5 ticks (staggered) instead of every tick; Life reads each bearer's health once a tick instead of twice; the Momentum tag reset loops over players instead of 10 scans of every entity; the ZyoN glide check reads player NBT only when elytra are worn.

### Text
- **RP** All new texts in English and French.

### Console (prepared on 2026-12-05, released with this version)
### Perception
- **DP** Erase uses Apoli's `mobs_ignore`: mobs that are not erased themselves never target an erased bearer, and one already chasing it gives up. The vanilla Invisibility effect on erased mobs is gone (`apoli:invisibility` already hides them).
- **DP** Perception in Reveal mode **on yourself** = true sight (`apoli:see_invisible`): you see beings hidden by Invisibility see-through, within 32 blocks.

#### Menus
- **DP RP** Network console (`apoli:gui`): `/trigger zy.cfg set 2` / `3` / `5` opens Controls, HUD or Network, with tabs and a HUD on / off button. The Network tab shows Flux, Sync, Resonance, tier, seals used and Siphons live. `set 4` still prints the controls in the chat.
- **DP RP** Pact window: the player a ZyoN asks gets an Accept / Refuse window; the chat buttons stay as a fallback.
- **RP** The controls text no longer mentions the radial console removed in beta.3, and lists the Link Emitter tuner.

#### One zip
- **DP** The datapack zip carries the resource pack's assets (Apoli 1.142+ loads a data pack's `assets/`). ZyoN - Resources is optional; with both installed, the same files load twice and nothing changes.

#### Compatibility
- Needs **Origins 1.55.0+** and **Apoli 1.147.0+** (the mod jar declares these minimums), with the same Apoli version on client and server.

---

## [1.0.0-beta.3] - 2026-12-05 · *Tuner*

### The Link Emitter is the tuner
- **DP RP** Hold the **Link Emitter in your main hand** and aim at one of your bearers (12 / 16 / 20 / 24 blocks for Mk I-IV): two **gauges** appear beside the crosshair. Left = **IN** (arrows down: what the bearer sends you), right = **OUT** (arrows up: what your network sends it), four notches each. **Sneak + wheel** = dose of the lit gauge (0 · 25 · 50 · 75 · 100 %); the wheel alone still changes item, and the seal dial no longer turns while the Emitter is in your main hand. **Right-click** = next gauge (IN, OUT, OPTION), then the bearer's **next seal**: each seal on a being has its own gauges, and "2/3" under the ring says which one you are tuning. Every notch clicks higher or lower and sparks on the bearer.
- **DP RP** One short line under the timer ring says what the dose does, live: Flux per second, % of wounds shared and taken, % of effect time passed on, borrowed armor and speed, Erase upkeep… The OPTION gauge holds the seal's option (Life isolation, Relay range, Alteration filter, Anchor recall/swap, and per bearer: Momentum pull/push/leash, Perception erase/reveal, Transfusion stat). Nothing in sight: network card, the wheel arms or locks the overload.
- **DP** Off-hand Emitter = launcher, unchanged. Holding **V** is now a read-only view of the same card; the radial console and the chat panel are gone.
- **RP** The card used to be drawn at twice its size (Apoli scales that bar ×2) across the ring; it now uses a half-height font and sits under the ring at normal size.
- **DP** Settings the gauges made redundant are gone (Essence per-stat weights, Siphon "stop at", Erase/Reveal suspend, Momentum distance, Alteration fire switch: fire now follows the harmful filter).

### Seal redesign
- **DP** **One link = one seal.** Two seals on the same being no longer share IN / OUT, and every one of them can be tuned (before, the emitter only ever showed the first one).
- **DP** **Essence becomes Transfusion**, and it is zero-sum: a bearer **gives** you its armor or its attack (max health from tier 6), and loses exactly what you gain. One stat per bearer (OPTION), IN doses it. At most +6 armor, +2 attack, +6 health in total. **Sealed on yourself**, Transfusion works the other way: you give your own stats to your Transfusion bearers (support). Speed is no longer part of it.
- **DP** **Momentum is the speed seal.** IN takes up to 30 % of the bearer's speed (it slows down, you speed up, +30 % at most, zero-sum). OUT is now the pull strength (0-100 %). OPTION per bearer: pull, push or **leash** (kept between 3 and 6 m: escort a villager, keep a mob at bay).
- **DP** **Erase and Reveal are one seal: Perception.** The mode is per bearer (OPTION); a hostile mob starts in Reveal, anything else in Erase. Existing Reveal seals keep working as Perception in Reveal mode. 8 seals to pick from instead of 9.
- **DP** **Siphon has a real impact.** No more 3-minute lock: the source **tires** (its yield drops to a quarter) and recovers when you let it rest (IN at 0 or seal removed). It is weakened and slowed while you drain it (stronger at full IN; players get hungry). When your Flux is full, the surplus turns into **Absorption** (tier 5+, stronger at tier 7) and still gives Resonance. The "stop at" option is gone.
- **DP** Transfusion and Perception can be put on yourself.

### Alteration fixed
- **DP** Sharing an effect switched the source's own effect to "hidden", so the sharing stopped after one second and the copy had no particles: a poisoned bearer looked like it shared nothing. Alteration now copies the **effects a bearer really carries** (any effect, modded ones included in ALL mode) with the same level and its **remaining time × IN × OUT** (max 60 s), with visible particles; the source keeps its own effect. Undead still shrug off Poison and Regeneration (vanilla rule).
- **DP** Tier 7 shatter bursts the bearer's harmful effects (any effect) on everything living within 4 blocks.

### Modded mobs
- **DP** Siphon counts any mob that can melee as dangerous (more Flux) and any mob with 100+ max health or in `#c:bosses` as a colossus, so modded mobs give the right yield. Emitter packets only stop on living beings.

### Emitter model and debug
- **RP** New Link Emitter, drawn like a vanilla tool: a wand with an open ceramic ring and a pulsing core that leaks sparks, one glowing cell per packet (2 / 3 / 3 / 4), iron, gold, diamond or netherite trim, a crossguard from Mk III, a Sigilite crown on Mk IV.
- **RP** New Sigilite Shard: a violet crystal cluster with a cyan vein that pulses toward the tip, and glints.
- **DP** `/function zy:debug/gear` (or **[GEAR]** in `/function zy:debug/help`) gives the four Emitters and 16 Sigilite shards.
- **DP** Emitters are recognised by their model alone, so crafted Mk II-IV (smithing) and given copies all work as launcher and tuner.

### Multiplayer consent
- **DP** Crouching no longer means consent. Sealing another player sends them a **pact request in chat** ([ACCEPT] / [REFUSE]); once accepted, that ZyoN can seal them until they click **[BREAK PACT]** (or `/trigger zy.ok set -1`), which also frees them at once. The pact survives the ZyoN's deaths. PvP mode (`zy:admin/pvp_on`) still needs no pact, and its seals cannot be broken early.

### Support, not damage
- **DP** All damage dealt by a ZyoN is **40 % lower**, from any source (melee, weapons, seals, overloads); ranged and spells lose **25 % more** (−55 % in total).
- **DP** **Life** now **splits** a wound between the bearers that receive it and **heals the wounded bearer** by what was sent: it protects allies (Gives) at the expense of monsters (Receives) instead of multiplying damage. Shattering a Life seal returns 30 % (60 % at tier 6) of the stored wounds instead of 50 %/100 %.

### Seal fixes
- **DP** Momentum no longer **hits** its bearers to move them (hurt animation, aggro): they drift smoothly toward you (or away) every half second, players included.
- **DP** Momentum slingshot fired twice on shatter.
- **DP** **Anchor** can be put on yourself (sneak + tap): shattering it swaps you with your nearest other Anchor bearer.
- **DP** The network overload setting reads in plain words: **allowed** (a 4th seal on one being makes it explode after 2 s) or **blocked** (3 seals max).
- **DP** Momentum **push** acted on bearers that were already far away; it now pushes bearers closer than 7 m (pull still stops at 4 m).
- **DP** Momentum **slingshot** (tier 4) only worked when shattering by hand; it now works with the aimed shatter too, players included.

### Network events
- **DP** Network events are now rare: about **one every 1-2 Minecraft days** of active network at first, at a random moment, down to half a day to a day at tier 6+. The first one no longer comes 2 minutes after picking the origin.
- **DP** New kinds of events unlock as you level up: **Drift** (tier 1, violet node: stay within 6 blocks for 5 s to fully regenerate the seal, or it weakens), **Echo** (tier 4, cyan node: hit it with an Emitter packet to refill your packets, +Flux +Resonance), **Cascade** (tier 6, two pink nodes: touch both within 15 s to regenerate every seal, or take a backlash). Spike and Intrusion stay.
- **DP** Hostiles lock onto your sigilite signature every 90-150 s instead of every 10 s (Jammer augment: 4-6 min).

### Link Emitter
- **DP** The origin screen shows the four Emitter recipes as **recipe badges** (new "Emitter Forge" entry), with the real Sigilite shard and emitter icons.

### Compatibility
- Checked against **Origins 1.55.0** and **Apoli 1.147.0** (NeoForge 1.21.1): no type, field or format ZyoN uses changed, so nothing in the packs had to move. Origins 1.53+ and Apoli 1.139+ still work. Apoli needs the same version on the client and the server.

## [1.0.0-beta.2] - 2026-12-03 · *Full Duplex*

### Full-duplex links
- **DP** Every bearer now has its **own two channels**: IN (what it sends into your network: drain, wounds, effects, stats) and OUT (what your network sends to it: wounds, effects, pull, erase, reveal), each from 0 to 4.
- **DP** Hold **V** and look at a bearer: a link card appears under the crosshair. **Wheel** sets IN, **sneak + wheel** sets OUT. Both at 0 pauses the link.
- **DP** Cable pulses follow the channels: they flow toward you, away from you, or both ways, grow with the level, and stop when the link is paused.
- **DP** The old global settings "Siphon flow" and "Life share" are replaced by the per-link channels; Erase and Reveal can now be paused per bearer.

### SFX update
- **RP** Every sound replaced: interface blips, laser shots, impacts, alarms, a space drone and a plasma flyby, cut and remixed from a set of sci-fi recordings (see `sounds/CREDITS.txt`). Still mono, so they are heard from where they happen.

### Smoother visuals
- **DP RP** Reticle timers and notification plates are now **timed on your side** (sent once, drawn every frame): no more jerky steps, and far fewer network updates.
- **DP** Links come alive: a pulse runs along each cable in the seal's colour. Siphon flows toward you, the other seals flow outward, and Life flows both ways. Overloaded links turn red with sparks, incidents turn amber, fading seals flicker, and dormant nodes glow grey.
- **RP** The images in the origin descriptions (HUD diagram, banner) scroll smoothly line by line instead of popping in and out. The banner no longer jitters.
- **RP** Darker, plainer origin-screen background for easier reading.

### Console
- **DP** The chat panel hint is readable again (it used a font without lowercase letters), and holding V again within 5 s no longer prints the panel twice.

### Notifications
- **DP RP** Network messages now appear on a **sci-fi plate**: angled caps, accent bars, a node and a filled wedge, sized to each message. It opens with a wipe, a scan line runs across it, and it fades out. Its colour follows the kind of message (alert, warning, info, network, success).

### Origin screen
- **DP RP** ZyoN has its own selection-screen skin (Origins 1.53+ `custom_gui`): navy circuit background, cyan frame with red nodes, cyan/violet name plate, scroll bar and threat icons. Only ZyoN's page changes; other origins and other packs are untouched.

### Fixes
- **DP** Link Emitter recipes load again (item name and lore must be JSON strings in recipe results).

### Console
- **DP** New mouse console: hold the 3rd key (or `/trigger zy.cfg set 4`) to open a styled panel of your seal in chat. Press T and click a value to route it; seal icons switch channel. Locked seals show their tier. The keys still work.
- **RP** Console fragments in the top bar are no longer framed like notifications.

## [1.0.0-beta.1] - 2026-11-18 · *Timers*

First public beta.

### Reticle timers
- **DP** Outer ring = main timer: Pulse, Pulse recharge (tier 5+, white flash + chime when ready), Oath, core lock.
- **DP** Diagonal arcs: ↖ charged hand / Essence kept · ↗ incident · ↙ drift countdown · ↘ weakest seal (last 30 s). Blink before the end.
- **RP** Ring, arcs and ready-flash textures; new HUD diagram and legend marks C-F (EN/FR).

### Sigilite, Link Emitter, Short Signal
- **DP** Sigilite Shards from deepslate ores / amethyst clusters (8 %) and ancient debris (ZyoN only).
- **DP** Link Emitter Mk I-IV (crafting + smithing): off-hand focus that throws the armed seal a few blocks away, no damage. Packets shown left of the crosshair.
- **DP** Short Signal: ranged and spell damage dealt by ZyoN -40 %.
- **RP** Shard and Emitter models/textures (animated), packet, 4 new sounds.

### Multiplayer & balance
- **DP** Sealing another player requires consent (crouching); sealed players crouch 4 s to break free; `/function zy:admin/pvp_on` for PvP servers.
- **DP** Sigilite: no shard with Silk Touch, amethyst clusters 3 %.
- **DP** Erase: erased beings cannot sprint (mobs slowed); upkeep 0.6 Flux/s per bearer.
- **RP** Framed notifications with category icons; lore names rewritten (original).

### Fixes
- **DP** Alteration: effects carried by a bearer (potions, beacons, mobs...) are shared again. Since 1.21 they were never detected.

### Sounds
- **RP** Every sound effect re-made from scratch (original synthesis, mono for positional audio). Kenney samples no longer used.


### Compatibility
- **RP** Removed the copies of Origins' selection-screen textures.
- **DP RP** Seal rings moved from `leather_horse_armor` to `tipped_arrow` (no clash with packs that use leather horse armor). Existing rings are converted.

### Performance & cleanup
- **DP** Rings riding their bearer skip the entity scan; Siphon drain countdown once per second.
- **DP** ~150 unused legacy files removed.
