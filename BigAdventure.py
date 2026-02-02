import random

# =====================
# CONFIG / CONSTANTS
# =====================
MAX_TILES = 100

# =====================
# PLAYER & ENEMY MODELS
# =====================
ENEMIES = [
    {"name": "Goblin", "health": 30, "strength": 6, "agility": 8},
    {"name": "Bandit", "health": 40, "strength": 8, "agility": 10},
    {"name": "Troll", "health": 55, "strength": 12, "agility": 4},
    {"name": "Dragon", "health": 120, "strength": 18, "agility": 10},
]

CLASSES = {
    "warrior": {"max_health": 120, "strength": 15, "agility": 5, "potions": 1, "potion_heal": 20},
    "mage": {"max_health": 80, "strength": 5, "agility": 10, "potions": 2, "potion_heal": 15, "mana": 100},
    "rogue": {"max_health": 90, "strength": 10, "agility": 15, "potions": 1, "potion_heal": 15},
    "druid": {"max_health": 100, "strength": 8, "agility": 12, "potions": 2, "potion_heal": 18, "mana": 80},
    "drunkard": {"max_health": 110, "strength": 12, "agility": 7, "potions": 1, "potion_heal": 22},
}


def make_player(name: str, class_key: str) -> dict:
    cls = CLASSES.get(class_key, CLASSES["warrior"])
    return {
        "name": name,
        "class": class_key if class_key in CLASSES else "warrior",
        "max_health": cls["max_health"],
        "health": cls["max_health"],
        "strength": cls["strength"],
        "agility": cls["agility"],
        "potions": cls.get("potions", 0),
        "potion_heal": cls.get("potion_heal", 15),
        "defending": False,  # used in combat
    }


def spawn_enemy(enemy_name: str) -> dict:
    base = next((e for e in ENEMIES if e["name"].lower() == enemy_name.lower()), None)
    if not base:
        base = random.choice(ENEMIES)
    # copy so we don't mutate the templates
    return {
        "name": base["name"],
        "max_health": base["health"],
        "health": base["health"],
        "strength": base["strength"],
        "agility": base["agility"],
        "defending": False,
    }


items = {
    "potion": {"type": "healing", "value": 20},
    "sword": {"type": "weapon", "value": 10},
    "shield": {"type": "armor", "value": 5},
    "spellbook": {"type": "magic", "value": 15},
    "beer": {"type": "healing", "value": 25},
    "lockpick": {"type": "tool", "value": 0},
    "nature_staff": {"type": "magic", "value": 12},
}

# =====================
# TILE EVENTS
# =====================
environments = {
    "forest": {"description": "A dense forest filled with towering trees.", "enemies": ["Goblin", "Bandit"], "tiles": range(1, 11)},
    "cave": {"description": "A dark, damp cave echoing with unknown sounds.", "enemies": ["Troll"], "tiles": range(11, 21)},
    "village": {"description": "A peaceful village with friendly inhabitants.", "enemies": [], "tiles": range(21, 31)},
    "river": {"description": "A flowing river with clear water.", "enemies": [], "tiles": range(31, 41)},
    "mountain": {"description": "A tall mountain with a challenging climb.", "enemies": ["Dragon"], "tiles": range(41, 51)},
    "castle": {"description": "An ancient castle full of history.", "enemies": [], "tiles": range(51, 61)},
    "dungeon": {"description": "A dangerous dungeon filled with traps.", "enemies": ["Goblin", "Troll"], "tiles": range(61, 76)},
    "end": {"description": "The final destination of your adventure.", "enemies": [], "tiles": range(76, 101)},
}

tile_events = {
    "find_item": "You found a {item_name}!",
    "encounter_enemy": "A wild {enemy_name} appears!",
    "nothing_happens": "You continue on your journey without incident.",
}

# 1) Danger generated once (stable board)
tile_danger = {i: random.choice(["low", "medium", "high"]) for i in range(1, 101)}

# =====================
# COMBAT HELPERS
# =====================

def clamp(n, lo, hi):
    return max(lo, min(hi, n))


def roll_hit(attacker_agility: int, defender_agility: int) -> bool:
    # base 70% then adjust by agility difference
    chance = 0.70 + (attacker_agility - defender_agility) * 0.02
    chance = clamp(chance, 0.10, 0.95)
    return random.random() < chance


def calc_damage(attacker_strength: int, crit_chance: float = 0.10) -> int:
    dmg = attacker_strength + random.randint(-2, 4)
    if random.random() < crit_chance:
        dmg = int(dmg * 1.6)
        print("Critical hit!")
    return max(1, dmg)


def apply_damage(target: dict, dmg: int):
    if target.get("defending"):
        dmg = max(1, dmg // 2)
        print("Block reduced damage!")
    target["health"] = max(0, target["health"] - dmg)


def player_turn(player: dict, enemy: dict) -> bool:
    """Return True if combat should continue, False if ended (flee or someone dead)."""
    player["defending"] = False

    print(
        f"\nPlayer {player['name']} HP: {player['health']}/{player['max_health']}  |  "
        f"Enemy {enemy['name']} HP: {enemy['health']}/{enemy['max_health']}"
    )
    print("Choose: [1] Attack  [2] Defend  [3] Heal  [4] Flee")
    choice = input("> ").strip()

    if choice == "1":
        if roll_hit(player["agility"], enemy["agility"]):
            dmg = calc_damage(player["strength"], crit_chance=0.12)
            apply_damage(enemy, dmg)
            print(f"You hit {enemy['name']} for {dmg} damage.")
        else:
            print("You missed!")
    elif choice == "2":
        player["defending"] = True
        print("You brace for impact (next damage halved).")
    elif choice == "3":
        if player["potions"] <= 0:
            print("No potions left.")
        else:
            player["potions"] -= 1
            heal = player.get("potion_heal", 15)
            player["health"] = min(player["max_health"], player["health"] + heal)
            print(f"You healed {heal} HP. Potions left: {player['potions']}")
    elif choice == "4":
        # flee chance based on agility advantage
        flee_chance = clamp(0.35 + (player["agility"] - enemy["agility"]) * 0.03, 0.10, 0.85)
        if random.random() < flee_chance:
            print("You escaped!")
            return False
        print("Escape failed!")
    else:
        print("Please choose 1-4.")
        return True  # retry, don't lose turn

    # check end after player action
    if enemy["health"] <= 0:
        print(f"You defeated {enemy['name']}!")
        return False

    return True


def enemy_turn(player: dict, enemy: dict):
    enemy["defending"] = False

    # simple AI: sometimes defend, usually attack
    if enemy["health"] < enemy["max_health"] * 0.25 and random.random() < 0.25:
        enemy["defending"] = True
        print(f"{enemy['name']} defends.")
        return

    if roll_hit(enemy["agility"], player["agility"]):
        dmg = calc_damage(enemy["strength"], crit_chance=0.08)
        apply_damage(player, dmg)
        print(f"{enemy['name']} hits you for {dmg}.")
    else:
        print(f"{enemy['name']} missed!")


def fight(player: dict, enemy: dict) -> bool:
    """Returns True if player survived, False if player died."""
    print(f"\nCombat starts! {enemy['name']} appears!")
    while player["health"] > 0 and enemy["health"] > 0:
        cont = player_turn(player, enemy)
        if not cont:
            break
        if enemy["health"] > 0:
            enemy_turn(player, enemy)

    if player["health"] <= 0:
        print("You were defeated...")
        return False

    # reward if enemy died
    if enemy["health"] <= 0:
        player["health"] = min(player["max_health"], player["health"] + 20)
        print(f"Victory bonus: +20 HP (now {player['health']}/{player['max_health']})")
    return True


# =====================
# HELPERS
# =====================

def get_environment_for_tile(tile_num: int) -> str:
    for env_name, info in environments.items():
        if tile_num in info["tiles"]:
            return env_name
    return "forest"  # fallback


def is_tile_dangerous(tile_num: int) -> bool:
    danger = tile_danger[tile_num]
    # tune these odds however you want
    odds = {"low": 0.15, "medium": 0.35, "high": 0.60}
    return random.random() < odds[danger]


def roll_event(tile_num: int):
    env = get_environment_for_tile(tile_num)
    if not is_tile_dangerous(tile_num) or not environments[env]["enemies"]:
        return ("nothing_happens", None)

    # pick between item vs enemy (you can add inventory later)
    if random.random() < 0.75:
        enemy = random.choice(environments[env]["enemies"])
        return ("encounter_enemy", enemy)

    return ("find_item", "Potion")


# =====================
# ENTRY POINT
# =====================

def main():
    print("Welcome to Big Adventure!")
    print("You find yourself at the start of a grand adventure.")
    print("Ready to explore the world and face challenges ahead!")

    ready = input("Ready to begin? (yes/no) ").strip().lower()
    if ready not in ("yes", "y"):
        print("Maybe next time. Goodbye!")
        return

    name = input("What is your name? ").strip()
    class_key = input("Choose class (warrior/mage/rogue/druid/drunkard): ").strip().lower()
    player = make_player(name, class_key)

    print(f"Welcome {player['name']} the {player['class'].capitalize()}!")

    tiles = 0
    while tiles < MAX_TILES and player["health"] > 0:
        input("Press Enter to roll the dice...")
        dice_roll = random.randint(1, 6)
        print(f"You rolled a {dice_roll}!")
        tiles = min(MAX_TILES, tiles + dice_roll)

        env = get_environment_for_tile(tiles)
        print(f"You moved to tile {tiles}, entering the {env}.")
        print(environments[env]["description"])

        event, payload = roll_event(tiles)
        if event == "encounter_enemy":
            enemy = spawn_enemy(payload)  # payload is enemy name string
            survived = fight(player, enemy)
            if not survived:
                print("Game Over.")
                return
        elif event == "find_item":
            print(tile_events["find_item"].format(item_name=payload))
        else:
            print(tile_events["nothing_happens"])

        if tiles >= MAX_TILES:
            print("You have reached the final tile!")
            break

        cont = input("Continue? (yes/no) ").strip().lower()
        if cont not in ("yes", "y"):
            print("You rest and end your journey for now.")
            break


if __name__ == "__main__":
    main()
