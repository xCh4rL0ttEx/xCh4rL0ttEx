<a href="https://xcharlottex.info"><img src="images/banner.png" alt="xCh4rL0ttEx: MCBE Script Developer, CEO of Sentinel Systems, Gamer girl, Alt girl" width="100%"></a>

# Hey there, I'm xCh4rL0ttEx

**MCBE script developer and CEO of Sentinel Systems.** I write scripts for Minecraft Bedrock and build tools that keep servers safer.
Gamer girl with black eyeliner, big headphones and an energy drink never far away.

- **Focus:** Script API Systems and Add-Ons for Minecraft Bedrock Edition.
- **Website:** [xcharlottex.info](https://xcharlottex.info)
- **Location:** [Sheffield, United Kingdom](https://maps.app.goo.gl/U6FiuC726irkio5a6)
- **Running:** [Sentinel-Database](https://sentinel-database.org/)
- **Contact:** [xCh4rL0ttEx on Discord](https://discord.com/users/1301679891724501004)

---

## Tech & Tools

**Languages**, from the ones I find easiest to the hardest:

<p>
  <img src="images/badges/python.svg" alt="Python" height="38">
  <img src="images/badges/lua.svg" alt="Lua" height="38">
  <img src="images/badges/javascript.svg" alt="JavaScript" height="38">
  <img src="images/badges/kotlin.svg" alt="Kotlin" height="38">
  <img src="images/badges/csharp.svg" alt="C#" height="38">
  <img src="images/badges/swift.svg" alt="Swift" height="38">
  <img src="images/badges/typescript.svg" alt="TypeScript" height="38">
  <img src="images/badges/java.svg" alt="Java" height="38">
  <img src="images/badges/c.svg" alt="C" height="38">
  <img src="images/badges/cpp.svg" alt="C++" height="38">
</p>

**Currently learning**, I don't know all of them just yet:

<p>
  <img src="images/badges/ruby-progress.svg?v=49" alt="Ruby, 49% learned" height="38">
  <img src="images/badges/rust-progress.svg?v=67" alt="Rust, 67% learned" height="38">
</p>

**Minecraft Bedrock**

<p>
  <img src="images/badges/script-api.svg" alt="Script API" height="38">
  <img src="images/badges/behaviour-packs.svg" alt="Behaviour packs" height="38">
  <img src="images/badges/json-ui.svg" alt="JSON UI" height="38">
  <img src="images/badges/custom-entities.svg" alt="Custom entities and items" height="38">
  <img src="images/badges/moderation-tools.svg" alt="Moderation tools" height="38">
</p>

**Web and tools**

<p>
  <img src="images/badges/html.svg" alt="HTML" height="38">
  <img src="images/badges/css.svg" alt="CSS" height="38">
  <img src="images/badges/rest-apis.svg" alt="REST APIs" height="38">
  <img src="images/badges/discord-webhooks.svg" alt="Discord webhooks" height="38">
  <img src="images/badges/git-github.svg" alt="Git and GitHub" height="38">
  <img src="images/badges/vs-code.svg" alt="VS Code" height="38">
  <img src="images/badges/bds.svg" alt="Bedrock Dedicated Server" height="38">
</p>

---

## My Setup

<table>
<tr>
<td valign="top">

| Part | What I use |
| :--- | :--- |
| **OS** | Linux Mint (Cinnamon edition) |
| **CPU** | AMD Ryzen 9 5900X (12 cores, AM4) |
| **CPU Cooler** | Arctic Liquid Freezer III 360 (360 mm AIO) |
| **Motherboard** | B550 ATX motherboard (3 M.2 slots) |
| **RAM** | 32 GB (2 x 16 GB) DDR4-3600 CL16 |
| **Main Storage** | MSI SPATIUM M482 1 TB PCIe 4.0 NVMe |
| **Secondary Storage** | 2 x MSI SPATIUM M461 4 TB PCIe 4.0 NVMe |
| **GPU** | MSI GAMING X SLIM RTX 4070 Ti SUPER 16 GB |
| **Case** | MSI MPG Sekira 100P ATX mid tower |
| **Power Supply** | MSI A750GL PCIE5 750 W 80+ Gold |

</td>
<td valign="top" align="center">
<img src="images/setup-card.svg" alt="My PC at a glance, as a Linux Mint desktop: 12 core Ryzen 9 5900X, RTX 4070 Ti SUPER 16 GB, 32 GB DDR4, 9 TB NVMe, 360 mm AIO, 750 W 80+ Gold, Linux Mint" width="330">
</td>
</tr>
</table>

---

## Projects

### [Sentinel-Database](https://sentinel-database.org/)

An automated Minecraft behaviour reporting and archival system. It logs, verifies and archives player behaviour across servers, so repeat offenders can't just hop to the next one. It takes reports from Minecraft and Discord with evidence media and keeps them archived, tracks hacker stats, flagged players, escalations and suspicious keywords, and lets you look players up by XUID, Minecraft UUID or Discord ID. Reports and news are shared with partner networks, and it's all run from an admin hub with a Discord bot.

### [Sentinel-Anticheat](https://github.com/xCh4rL0ttEx/Sentinel-Anticheat)

An anti-cheat plugin for Minecraft Java servers running Paper, with 34 checks covering movement (fly, speed, horse fly, timer, spider, glide, phase and more), combat (reach, killaura, criticals, auto clicker, velocity, faked damage, illegal weapons), items (fast bow, fast eat, auto totem) and the world (scaffold, nuker, ghost hand, x-ray). Each check kicks or bans by itself depending on how serious it is, and movement cheats get pulled back to where they were. It connects to Sentinel-Database on its own with no setup: cheaters it bans are reported with a detection log and a map of their movement, and players already confirmed as cheaters are stopped from joining. Lag compensation keeps laggy players from being flagged, Bedrock players joining through Geyser are handled fairly, and it can switch on Paper's layered anti-xray from the menu. Staff get alerts in chat and on Discord, and `/sentinel` opens one menu for players, checks, punishments, freezing, spectating and first-person replays of the 30 seconds before every flag. [See the code](https://github.com/xCh4rL0ttEx/Sentinel-Anticheat)

### [Player List HUD](https://github.com/xCh4rL0ttEx/Player-List-HUD)

A plugin for Minecraft Java servers running Paper. It tidies up the Tab list with ranks, ping and a player count, and adds a `/players` menu with heads, pages and search. Players don't need to install anything. The top of the Tab list shows the server name and player count, the bottom shows your ping and the server's TPS, and ranks sit in front of names with the highest ranks first, sorted by name or by ping. The menu shows 45 players a page so it still works when the Tab list is full, updates while it's open, and `/players <gamertag>` opens it straight to a search. Ranks are set in `config.yml` and given out with permissions, vanished players stay hidden from anyone who isn't allowed to see them, and GitHub builds a fresh `.jar` after every change. [See the code](https://github.com/xCh4rL0ttEx/Player-List-HUD)

### [Player Bounties](https://github.com/xCh4rL0ttEx/Player-Bounties)

A plugin for Minecraft Java servers running Paper that lets players put money on each other's heads, and whoever gets the kill gets paid. `/bounty set <player> <amount>` takes the money and puts it on their head, with amounts like `500`, `2.5k` or `1m`, and bounties from different players stack up. `/bounty` opens a board with a head for every wanted player, highest reward first, showing the reward, how many bounties there are, who put up the most and if they're online. Kill a wanted player and the reward is yours, with a message to the whole server. You can't claim bounties you placed yourself, and alts on the same connection can't farm them. Bounties are saved through restarts, wanted players get a warning when they join, and everything from the cooldown to every message can be changed in `config.yml`. It's written in Kotlin and Java, and uses server money through Vault. [See the code](https://github.com/xCh4rL0ttEx/Player-Bounties)

### [Player Economy](https://github.com/xCh4rL0ttEx/Player-Economy)

A plugin for Minecraft Java servers running Paper that gives every player a balance, made to go with Player Bounties. New players get starting money, `/balance` shows what you've got, `/pay` sends money to other players even when they're offline, and `/baltop` lists the richest players with pages and the server total. Admins can give, take, set or reset money with `/eco`. The currency symbol, names, decimal places, starting money and an optional highest balance are all set in `config.yml`, and balances save every minute and when the server stops. It plugs into Vault, so any other plugin that uses Vault for money works with it too. Written in Java and Kotlin. [See the code](https://github.com/xCh4rL0ttEx/Player-Economy)

### [Player Keystrokes](https://github.com/xCh4rL0ttEx/Player-Keystrokes)

Shows every key and click a player presses in Minecraft Java: W, A, S, D, jump, sneak, sprint, left and right click, and clicks per second. It comes as a Paper plugin for servers and a Fabric mod for players. On servers, players see their own keys on the action bar, a boss bar or the sidebar, spectators see the keys of whoever they're watching, and staff can watch anyone. Each player picks their own colours and style from `/keystrokes settings`, and server owners can lock any of it. The mod draws the classic key boxes on screen, with a settings screen for presets, any hex colour, a rainbow mode, see-through sliders, size, rounded corners and outlines, and the keys can be dragged anywhere on screen. Written in Java and Kotlin. [See the code](https://github.com/xCh4rL0ttEx/Player-Keystrokes)

### [Player Homes](https://github.com/xCh4rL0ttEx/Player-Homes)

A plugin for Minecraft Java servers running Paper that lets players save homes and get back to them. `/sethome` saves where you're standing, `/home` takes you there, and `/homes` opens a menu with an icon for each home based on its world, where you click to teleport or shift-right-click twice to delete. Teleports wait a few seconds and cancel if you move or get hurt, with a cooldown after. Players get 3 homes to start, and more can be given out with permissions. Admins can look at anyone's homes, and setting or using a home can cost money through Vault if the server wants. Written in Kotlin and Java. [See the code](https://github.com/xCh4rL0ttEx/Player-Homes)

### [Player Jobs](https://github.com/xCh4rL0ttEx/Player-Jobs)

A plugin for Minecraft Java servers running Paper that pays players for the work they do, made to go with Player Economy. There are six jobs, Miner, Woodcutter, Farmer, Digger, Hunter and Fisher, and players can have two at once. Every job levels up as you work, with more pay at each level up to level 50, and a message above the hotbar shows what you just earned. Blocks players placed themselves and mobs from spawners don't pay, and crops only pay when they're fully grown, so it can't be farmed. `/jobs` opens a menu to join or leave jobs, with stats and a leaderboard, and the pay for everything is set in `config.yml`. Written in Kotlin and Java, and pays through Vault. [See the code](https://github.com/xCh4rL0ttEx/Player-Jobs)

### [Player Shops](https://github.com/xCh4rL0ttEx/Player-Shops)

A chest shop plugin for Minecraft Java servers running Paper. Put a `[Shop]` sign on a chest, trapped chest or barrel and a menu asks whether it sells to players or buys from them, how many items per trade and the price. The first item in the chest is what gets traded. Other players right-click to trade and left-click to see the details. Only the owner can open or break a shop, and hoppers and explosions can't touch it. `[Admin Shop]` signs never run out of stock or money. Servers can limit how many shops each player has, charge to make one, or take a tax on sales. Written in Kotlin and Java, and uses Vault for money. [See the code](https://github.com/xCh4rL0ttEx/Player-Shops)

### [Player Chat](https://github.com/xCh4rL0ttEx/Player-Chat)

A chat plugin for Minecraft Java servers running Paper. Chat formats can be different for admins, staff and everyone else, and rank prefixes from Vault and LuckPerms show up in chat. Saying a player's name or `@name` lights it up and plays a sound for them, `/msg` and `/reply` send private messages, and `/ignore` hides someone's chat and messages for good. Typing `[item]` shows off what you're holding, with a hover to see the whole item. A word filter, a caps filter and anti-spam keep chat clean, and staff can clear chat, lock it, or read private messages with social spy. Custom join and leave messages welcome new players with their player number. Written in Kotlin and Java. [See the code](https://github.com/xCh4rL0ttEx/Player-Chat)

### [Player Kits](https://github.com/xCh4rL0ttEx/Player-Kits)

A kits plugin for Minecraft Java servers running Paper. `/kit` opens a menu showing every kit and whether it's ready, waiting, locked or already claimed, where players left-click to claim one or right-click to look inside first. Kits can have cooldowns like a day or a week, be one-time only, need a permission for ranks like VIP, or cost money through Vault. New players get a starter kit the first time they join. Staff make kits in game straight from their inventory with `/kit create`, change the items in a chest with `/kit edit`, and set everything else with `/kit set`, keeping enchantments and custom items exactly as they are. Written in Kotlin and Java. [See the code](https://github.com/xCh4rL0ttEx/Player-Kits)

### [Player Graves](https://github.com/xCh4rL0ttEx/Player-Graves)

A graves plugin for Minecraft Java servers running Paper. When you die, your items and XP go into a grave instead of scattering on the ground, marked by your own head with your name and the time left floating above it. It's locked to you for 5 minutes, then anyone can open it, and after 30 minutes whatever is left drops. Right-click it to get everything back in the slots it was in. You respawn with a compass that points to it, and `/graves` shows where your graves are, how far away and how long is left. If you die in the void or lava, the grave goes where you last stood safely, and explosions, pistons and other players can't break it. The times, XP and every message can be changed in `config.yml`. Written in Kotlin and Java. [See the code](https://github.com/xCh4rL0ttEx/Player-Graves)

### [Player Map](https://github.com/xCh4rL0ttEx/Player-Map)

A minimap for Minecraft Java, with a Fabric mod for players and a Paper plugin for servers. The mod shows the land around you in the corner of your screen, with shaded hills, your coordinates and five zoom levels, and switches to a cave map when you're underground or in the Nether. Mobs show as small pictures of their own faces, with a coloured edge for hostile mobs, bosses, water animals and other animals, and other players show as white dots unless they're sneaking or invisible. You can pick the colour of your own arrow, turn the map with you or keep north up, and move it to any corner. The plugin gives staff a `/playermap` menu to allow or block the map, players, mobs and caves for anyone using the mod, with different rules for each world. Written in Kotlin and Java. [See the code](https://github.com/xCh4rL0ttEx/Player-Map)

### [One in a Binary](https://xcharlottex.info/1inabinary/)

A daily coding trivia game where the rarest answer wins. Everyone gets the same 7 prompts each day, like "Name a Git command" or "Name an HTML tag", with 25 seconds for each. Any valid answer scores, but the more obscure it is the more it's worth, from Hello World up through Works on My Machine, Undocumented and Legacy Code. Each prompt also hides one answer, picked fresh every day, worth the full 100: the One in a Binary. There are over 1,300 answers across 24 prompts, small typos are forgiven, and there's an unlimited mode, stats with streaks, and a result you can paste into Discord. The game is written in TypeScript, a Rust checker scans every answer for mistakes on each push, and a Ruby script shows any day's prompts ahead of time. [Play it](https://xcharlottex.info/1inabinary/) · [See the code](https://github.com/xCh4rL0ttEx/1inabinary)

---

<sub>© 2026 xCh4rL0ttEx. All rights reserved. Please don't copy or reuse the text or images.</sub>
