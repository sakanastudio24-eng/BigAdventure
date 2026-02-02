# =====================
# CONFIG / CONSTANTS
# =====================

# =====================
# PLAYER & ENEMY MODELS
# =====================
player = {
    "name": "Hero",
    "health": 100,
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
    "shield": {"type": "armor", "value": 5}
    }

classes = {
    "warrior": {"health": 120, "strength": 15, "agility": 5, "potion": {"healing": 20}},
    "mage": {"health": 80, "strength": 5, "agility": 10, "mana": 100, "spell_power": 20, "potion": {"healing": 15, "mana": 30}},
    "rogue": {"health": 90, "strength": 10, "agility": 15, "potion": {"healing": 15}}
    }

# =====================
# UTILITIES
# =====================

# =====================
# COMBAT SYSTEM
# =====================

# =====================
# TILE EVENTS
# =====================

# =====================
# GAME FLOW
# =====================
world_map = {
    "tiles": [
        ["start", "forest", "cave"],
        ["village", "river", "mountain"],
        ["castle", "dungeon", "end"]
        ],
    }
environments = {
    "forest": {"description": "A dense forest filled with towering trees.", "enemies": ["Goblin", "Bandit"]},
    "cave": {"description": "A dark, damp cave echoing with unknown sounds.", "enemies": ["Troll"]},
    "village": {"description": "A peaceful village with friendly inhabitants.", "enemies": []},
    "river": {"description": "A flowing river with clear water.", "enemies": []},
    "mountain": {"description": "A tall mountain with a challenging climb.", "enemies": ["Dragon"]},
    "castle": {"description": "An ancient castle full of history.", "enemies": []},
    "dungeon": {"description": "A dangerous dungeon filled with traps.", "enemies": ["Goblin", "Troll"]},
    }
# =====================
# ENTRY POINT
# =====================
