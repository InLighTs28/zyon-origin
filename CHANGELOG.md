# Changelog

All notable changes to **ZyoN** (datapack) and **ZyoN - Resources** (resource pack).
Both packs share the same version number and must be used together.

Format: one section per version, newest first. `DP` = datapack, `RP` = resource pack.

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
