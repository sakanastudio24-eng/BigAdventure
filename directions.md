1) Core pitch (what the reviewer should understand fast)

A terminal-based mini RPG where the player travels across a 60-tile board. Each turn they roll dice, move forward, and face a tile event (combat, loot, trap, rest, story). The final tile is a boss fight. Winning fights grants HP +20 and occasional rewards.

2) Player setup flow
Step 1: Character select

3–4 character types (ex: Warrior / Rogue / Mage)

Each has starting stats (HP, luck, stealth, heals)

Step 2: Name

Player enters their name

Store it in player object/dict

Step 3: Intro

Short story setup + explains rules:

Roll → move

Tiles trigger events

Combat options

Boss at tile 60

3) Game state (what variables exist)

You’ll track these in one player dict + a few game variables.

Player state

name

class

hp, max_hp

luck (affects crit + loot + avoiding traps maybe)

stealth (affects avoiding combat)

heals (how many heals available)

position (tile number 1–60)

wins (enemies defeated)

Optional: inventory (small list)

World state

board_end = 60

visited_tiles (optional)

rng for dice + enemy behavior

4) Turn loop (the main board gameplay)

Each “idle” turn follows the same structure:

Show status

tile position

player HP / heals / stats

Roll dice (1–6)

move forward but don’t exceed 60

Resolve tile

determine event type based on tile number

run that event logic

Check end conditions

if HP <= 0 → game over

if position == 60 → boss fight → ending

5) Tile system (what can happen on tiles)

You want variety but still predictable structure.

Event types

Combat

Rest

Trap

Loot/Reward

Story/Scene

Boss (tile 60)

How to decide tile event

Pick one:

Option A (simple): random weighted choice (combat more common later)

Option B (designed): specific tiles are fixed story beats (10/20/30/40/50), everything else random

6) Combat system (your repeated “fight loop”)

Combat repeats until enemy HP or player HP hits 0.

Combat UI must show every turn:

Player: name + hp

Enemy: name + hp

Player actions each turn

Attack: deals damage

Defend: reduces next hit a little

Block: reduces next hit more

Heal: only if heals available

Enemy turn

Enemy attacks based on RNG

Optional: enemy behavior changes (aggressive vs cautious)

Win rewards (your spec)

When enemy defeated:

Player gains +20 HP

Add “other rewards” (choose 1):

+1 heal

+maxHP

+luck

+stealth

small item

7) Difficulty scaling (so later tiles feel harder)

Tie enemy strength to:

current tile number OR tile “tier” (1–10, 11–20, etc.)

Scaling knobs:

enemy HP increases per tier

enemy damage increases per tier

boss is strongest

8) Boss tile (tile 60 ending)

Final tile always triggers:

boss intro scene

boss battle loop

outcome:

win → ending narrative

lose → game over narrative

Optional: let user restart from tile 1 or quit.

9) Output + UX (what makes it feel polished)

Clear prompts (“Choose 1–4”)

Reject invalid input gracefully

Use small pacing (optional tiny delays)

Keep text readable (no walls)

10) Function list (what you’ll implement)
Setup

create_player()

intro(player)

Board loop

roll_dice()

move_player(player, roll)

get_tile_event(tile)

resolve_tile(player, tile)

Combat

make_enemy(tile)

battle(player, enemy)

player_turn(player, enemy)

enemy_turn(player, enemy)

reward_player(player)

Helpers

ask_choice(prompt, options)

clamp_hp(player)

11) What you’ll deliver (submission checklist)

terminal_game.py runs without errors

Has 2+ choices at each step (movement choices or combat choices)

Includes:

character selection

naming

board travel

combat loop

rewards

final boss + ending