# =====================
# CONFIG / CONSTANTS
# =====================
import random
diceRoll = random.randint(1, 6)
tiles = 0 + diceRoll
MAX_TILES = 100

# =====================
# PLAYER & ENEMY MODELS
# =====================
player = {
    "name": "",
    "class": "",
    "health": 100,
    "strength": 10,
    "agility": 10,
    "inventory": []
    }

enemy = {
    ["name": "Goblin", "health": 30],
    ["name": "Troll", "health": 50],
    ["name": "Dragon", "health": 100],
    ["name": "Bandit", "health": 40]
    }

items = {
    "potion": {"type": "healing", "value": 20},
    "sword": {"type": "weapon", "value": 10},
    "shield": {"type": "armor", "value": 5},
    "spellbook": {"type": "magic", "value": 15},
    "beer": {"type": "healing", "value": 25},
    "lockpick": {"type": "tool", "value": 0},
    "nature_staff": {"type": "magic", "value": 12}
    }

classes = {
    "warrior": {"health": 120, "strength": 15, "agility": 5, "potion": {"healing": 20}, "items": ["sword", "shield"]},
    "mage": {"health": 80, "strength": 5, "agility": 10, "mana": 100, "spell_power": 20, "potion": {"healing": 15, "mana": 30}}, "items": ["spellbook"]},
    "rogue": {"health": 90, "strength": 10, "agility": 15, "potion": {"healing": 15}}, "items": ["dagger", "lockpick"]},
    "druid": {"health": 100, "strength": 8, "agility": 12, "mana": 80, "spell_power": 15, "potion": {"healing": 18, "mana": 25}}, "items": ["nature_staff"]},
    "drunkard": {"health": 110, "strength": 12, "agility": 7, "potion": {"healing": 22}}, "items": ["beer"]
    }
player_class = input("Enter your class: ").lower()

# =====================
# UTILITIES
# =====================


# =====================
# TILE EVENTS
# =====================
environments = {
    "forest":   {"description": "A dense forest filled with towering trees.", "enemies": ["Goblin", "Bandit"], "tiles": range(1, 11)},
    "cave":     {"description": "A dark, damp cave echoing with unknown sounds.", "enemies": ["Troll"],         "tiles": range(11, 21)},
    "village":  {"description": "A peaceful village with friendly inhabitants.", "enemies": [],                "tiles": range(21, 31)},
    "river":    {"description": "A flowing river with clear water.",            "enemies": [],                "tiles": range(31, 41)},
    "mountain": {"description": "A tall mountain with a challenging climb.",    "enemies": ["Dragon"],        "tiles": range(41, 51)},
    "castle":   {"description": "An ancient castle full of history.",           "enemies": [],                "tiles": range(51, 61)},
    "dungeon":  {"description": "A dangerous dungeon filled with traps.",       "enemies": ["Goblin", "Troll"],"tiles": range(61, 76)},
    "end":      {"description": "The final destination of your adventure.",     "enemies": [],                "tiles": range(76, 101)},
}

tile_events = {
    "find_item": "You found a {item_name}!",
    "encounter_enemy": "A wild {enemy_name} appears!",
    "nothing_happens": "You continue on your journey without incident.",
}

# 1) Danger generated once (stable board)
tile_danger = {i: random.choice(["low", "medium", "high"]) for i in range(1, 101)}

# =====================
# HELPERS
# =====================
def attacked_by_enemy(player, enemy):
    pass  print("You have been attacked by", enemy["name"])
    if player class == "warrior":
        print (f"Enemy {enemy['name']} spons from the shadows!")
        input("You can chouse")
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

# Example usage:
# tile = 14
# env = get_environment_for_tile(tile)
# event, payload = roll_event(tile)
# print("Tile:", tile, "Env:", env, "Danger:", tile_danger[tile], "Event:", event, payload)

# Player death handling placeholder
# and try again option and restart game
# =====================
# ENTRY POINT
# =====================
print("Welcome to Big Adventure!")
print("You find yourself at the start of a grand adventure.")
print('Ready to explore the world and face challenges ahead!')
input("Yes/No? ")

if input == "Yes":
    print("Great! Let's begin your adventure.")
else:
    print("Maybe next time. Goodbye!")
    exit()

print("What is your name?")
player["name"] = input()
print(f"Welcome, {player['name']}! Your adventure begins now.")

print("choose your class: Warrior, Mage, Rogue")
if player_class in classes:
    player.update(classes[player_class])
    print(f"You have chosen the {player_class.capitalize()} class!")
else:
    print("Invalid class choice. Defaulting to Warrior.")
    player.update(classes["warrior"])

if player_class == "warrior":
    print("You have 100 mana to cast spells! And a sword and shield!")
    print("also 120hp, 15 strength!, and 5 agility!, and a healing potion that restores 20hp!")

elif player_class == "mage":
    print("You have high health and strength for close combat! And a spellbook!")
    print("also 80hp, 5 strength!, and 10 agility!, mana 100 to cast spells, spell power 20, and a healing potion that restores 15hp and a mana potion that restores 30mana!")

elif player_class == "rogue":
    print("You have high agility for quick attacks and evasion! And a dagger and lockpick!")
    print("also 90hp, 10 strength!, and 15 agility!, and a healing potion that restores 15hp!")

elif player_class == "druid":
    print("You can use nature magic to heal and protect yourself! And a nature staff!")
    print("also 100hp, 8 strength!, and 12 agility!, mana 80 to cast spells, spell power 15, and a healing potion that restores 18hp and a mana potion that restores 25mana!")

elif player_class == "drunkard":
    print("You have a unique fighting style fueled by your drinks! And a beer!")
    print("also 110hp, 12 strength!, and 7 agility!, and a healing potion that restores 22hp!")

#classes = {
#    "warrior": {"health": 120, "strength": 15, "agility": 5, "potion": {"healing": 20}},
#    "mage": {"health": 80, "strength": 5, "agility": 10, "mana": 100, "spell_power": 20, "potion": {"healing": 15, "mana": 30}},
#    "rogue": {"health": 90, "strength": 10, "agility": 15, "potion": {"healing": 15}},
#    "druid": {"health": 100, "strength": 8, "agility": 12, "mana": 80, "spell_power": 15, "potion": {"healing": 18, "mana": 25}},
#    "drunkard": {"health": 110, "strength": 12, "agility": 7, "potion": {"healing": 22}}
#    }
print(f"ready to explore the world, {player['name']} the {player_class.capitalize()}?!")
input("Yes/No? ")
if input == "Yes":
    print("Let's go!")
else:
    print("Maybe next time. Goodbye!")
    exit()

print("You step onto the first tile of your adventure...")
print("You see a dense forest ahead. The trees tower above you, their leaves forming a thick canopy that filters the sunlight.")
print("The air is filled with the sounds of chirping birds and rustling leaves.")
print("You feel a sense of excitement and anticipation as you prepare to explore the forest.")
print("Time..to..ROLL THE DICE!")
diceRoll = random.randint(1, 6)
print(f"You rolled a {diceRoll}!")
tiles += diceRoll
if 
if tiles > MAX_TILES:
    (print("You have reached the maximum number of tiles. You have reached the boss tile!"))
    tiles = MAX_TILES
# =====================
# COMBAT SYSTEM
# =====================
# starting combat system placeholder

#announce_combat = "A wild {enemy_name} appears!"

#tell player_health = "Your health: {player_health}" and enemy_health = "Enemy health: {enemy_health}"
#display_options = ["1. Attack", "2. Use Item", "3. Flee"]

#admit defeated party
# ending combat system placeholder

#win event
#reward player with loot
# =====================
# Loseing loop
# =====================
