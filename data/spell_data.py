# Author: Matthew Willingham
# Date: 08/08/2026
# Description: Spell data information

SPELLS = [
    {
        "name": "Fire Bolt",
        "level": 0,
        "school": "Evocation",
        "casting_time": "1 action",
        "range": "120 feet",
        "duration": "Instantaneous",
        "components": "V, S",
        "concentration": False,
        "ritual": False,
        "description": (
            "You hurl a mote of fire at a creature or object "
            "within range."
        ),
    },

    {
        "name": "Mage Hand",
        "level": 0,
        "school": "Conjuration",
        "casting_time": "1 action",
        "range": "30 feet",
        "duration": "1 minute",
        "components": "V, S",
        "concentration": False,
        "ritual": False,
        "description": (
            "A spectral hand appears at a point you choose "
            "within range."
        ),
    },

    {
        "name": "Magic Missile",
        "level": 1,
        "school": "Evocation",
        "casting_time": "1 action",
        "range": "120 feet",
        "duration": "Instantaneous",
        "components": "V, S",
        "concentration": False,
        "ritual": False,
        "description": (
            "You create three glowing darts of magical force."
        ),
    },

    {
        "name": "Shield",
        "level": 1,
        "school": "Abjuration",
        "casting_time": "1 reaction",
        "range": "Self",
        "duration": "1 round",
        "components": "V, S",
        "concentration": False,
        "ritual": False,
        "description": (
            "An invisible barrier of magical force appears "
            "and protects you."
        ),
    },

    {
        "name": "Cure Wounds",
        "level": 1,
        "school": "Evocation",
        "casting_time": "1 action",
        "range": "Touch",
        "duration": "Instantaneous",
        "components": "V, S",
        "concentration": False,
        "ritual": False,
        "description": (
            "A creature you touch regains hit points."
        ),
    },

    {
        "name": "Misty Step",
        "level": 2,
        "school": "Conjuration",
        "casting_time": "1 bonus action",
        "range": "Self",
        "duration": "Instantaneous",
        "components": "V",
        "concentration": False,
        "ritual": False,
        "description": (
            "You teleport to an unoccupied space you can see."
        ),
    },

    {
        "name": "Hold Person",
        "level": 2,
        "school": "Enchantment",
        "casting_time": "1 action",
        "range": "60 feet",
        "duration": "Up to 1 minute",
        "components": "V, S, M",
        "concentration": True,
        "ritual": False,
        "description": (
            "You attempt to magically paralyze a humanoid "
            "within range."
        ),
    },

    {
        "name": "Fireball",
        "level": 3,
        "school": "Evocation",
        "casting_time": "1 action",
        "range": "150 feet",
        "duration": "Instantaneous",
        "components": "V, S, M",
        "concentration": False,
        "ritual": False,
        "description": (
            "A bright streak erupts into an explosion of flame "
            "at a point you choose."
        ),
    },

    {
        "name": "Counterspell",
        "level": 3,
        "school": "Abjuration",
        "casting_time": "1 reaction",
        "range": "60 feet",
        "duration": "Instantaneous",
        "components": "S",
        "concentration": False,
        "ritual": False,
        "description": (
            "You attempt to interrupt another creature while "
            "it is casting a spell."
        ),
    },

    {
        "name": "Fly",
        "level": 3,
        "school": "Transmutation",
        "casting_time": "1 action",
        "range": "Touch",
        "duration": "Up to 10 minutes",
        "components": "V, S, M",
        "concentration": True,
        "ritual": False,
        "description": (
            "A willing creature you touch gains a flying speed."
        ),
    },
]