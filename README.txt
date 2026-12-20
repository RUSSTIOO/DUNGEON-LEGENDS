DUNGEON LEGENDS — FULL UI & PROGRESSION PRESENTATION OVERHAUL
============================================================

LATEST UPDATE
- Rebuilt the Treasure Vault around three clear victory chests, visible progress,
  ready/opened states and compact collection milestones.
- Removed the free mystery-gift reward from the Rewards screen. The vault now
  focuses on earned battle chests; code redemption is tucked into a collapsible
  section.
- Moved the large title/hero banner into the Home screen so it no longer takes
  up space on Battle, Deck, Shop, Rewards or other sections.
- Simplified the Home progression panel and reduced duplicated reward prompts.
- Applied a cleaner, consistent panel, spacing, typography and responsive layout
  across the game while preserving the existing bottom navigation.
- Kept the original dl_save localStorage key and existing progression data.

DUNGEON LEGENDS — ARENA & PROGRESSION UPDATE
============================================


FROSTFALL FESTIVAL EVENT & DRAGON ARENA UPDATE
----------------------------------------------
- The More destination now opens the Frostfall Festival event hub directly.
- Rebuilt the event page as a compact hub with collapsible challenges, shop and
  achievements, reducing the long, crowded scroll.
- Folded the 21-day reward track into a closed-by-default calendar that expands
  to show all 21 claimable/locked/claimed days.
- Replaced the old tap-to-damage Ancient Frost Dragon panel with a matchmaking-
  style queue that starts a troop-deployment arena match against the dragon.
- The dragon appears on the opponent side of the arena and periodically throws
  animated snowballs at deployed player troops, dealing damage and slowing them.
- Added custom illustrated wooden, arcane and royal chest icons to the Treasure
  Vault instead of the generic placeholder glyph.
- The matchmaking queue currently pairs the player with the local dragon AI; it
  is not online player-versus-player matchmaking and needs a server to support that.
- Existing dl_save progression and deck structures are retained.

RUNNING THE GAME
1. Extract the ZIP archive.
2. Open Dungeon_Legends/index.html in a modern browser (Chrome, Edge, Firefox or Safari).
3. The game runs locally; no installation or internet connection is required.

WHAT'S NEW IN THIS MILESTONE
- Reworked fantasy stone towers with distinct enemy fortress styling.
- Equippable player tower appearances. Royal Stone is the default; Frost Citadel,
  Shadowsteel and Obsidian can be unlocked from the Wandering Merchant.
- Four spell cards: Emberstorm, Frost Nova, Royal Rally and Meteorfall.
  Spells are card unlocks and can be added to the four-card deck after discovery.
- Card levels with gentle stat scaling, card-copy requirements and coin costs.
- Three Training Ground chambers. Assign an unlocked troop to a chamber; each
  10-minute session grants one copy toward that card's next level.
- Wandering Merchant offers rotating trades. There is a disclosed 22% chance
  that the merchant scams the player and takes the offered coins without reward.
- More profile banner choices and consistent custom coin and gem artwork that
  does not depend on the device emoji font.
- Pack rewards show illustrated card faces rather than emoji character art.

PROGRESSION NOTES
- Existing starter cards remain available.
- Other troops and spells must be unlocked through chests, packs, festival
  rewards or merchant offers before they can be added to a deck.
- Card levels are saved per card. Level 1 to 2 requires 10 copies and 90 coins;
  later levels require progressively more copies and coins.
- Training timers use the device's real clock. Leaving the page does not cancel
  training; return after the timer completes and collect the copy.
- Merchant stock rotates every six hours. Trades are optional and require a
  confirmation acknowledging the scam risk.

SAVE DATA
The game stores progress in browser localStorage under the key "dl_save".
Use the same browser profile to keep the same save. Clearing browser site data
will remove local progress, so export/back up your browser data before doing so.

PROJECT STATUS
This is an evolving single-player browser prototype. The update preserves the
existing project structure and adds systems incrementally. It is not yet a
networked multiplayer service and does not include server-side accounts,
anti-cheat or cloud saves. Those are separate requirements for a public release.

COMBAT INTELLIGENCE & TROOP ANIMATION UPDATE
--------------------------------------------
- Added role-based troop behavior: tanks, melee, ranged, assassins, support,
  area attackers, defenders and a dedicated building-pressure role.
- Added lane-aware target selection, backline prioritisation for assassins,
  frontline taunts, pursuit limits, dynamic spacing and cross-river movement.
- Added differentiated movement, attack, casting, hit and defeat animations,
  facing direction, troop role labels, health feedback, impact particles and
  visible status effects.
- Added tactical abilities for selected troops, including Shadowstep, Taunt,
  Burning Ground, Shield Wall, Frost Ward, roots, healing and area strikes.
- Added a Tactical Details action to troop cards with level-scaled health and
  damage, attack interval, movement speed, range, deployment cost, role,
  ability, strengths and weaknesses.
- Combat-only state is transient. Existing progression continues to use the
  dl_save localStorage key and the existing card/deck/save structures.


STRATEGIC FORMATION & UI POLISH UPDATE
--------------------------------------
- Enemy reinforcements now deploy in rotating, role-composed waves with lane
  balancing and frontline/backline placement instead of an unstructured random
  troop pick.
- Player deployments retain the chosen lane and snap into role-aware rows:
  vanguard, backline, midline or flanker.
- Target selection now weighs troop role, target vulnerability, taunt effects,
  lane commitment and tactical distance.
- Responsive layout rules align navigation, panels, card grids and battle controls
  across phone, tablet and desktop widths without horizontal page overflow.
- Device emoji artwork is replaced at render time by a consistent Dungeon Legends
  DL shield-sigil system with category-tinted colors. The saved progression data
  and dl_save format are unchanged.

VISUAL UPDATE — ARTICULATED TROOPS
- Rebuilt the eight core troop illustrations as shaded, full-body SVG characters.
- Added layered cloth, metal, skin and highlight gradients, plus soft cast shadows.
- Troops now swing their arms and legs while advancing, sway their capes, brace when attacking, and react when hit.
- Increased battlefield sprite size slightly so characters read more clearly during combat.
- Kept the existing game structure, card IDs, combat data, save key and progression format intact.
