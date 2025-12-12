"""story_data.py
Stores all story nodes and logic.
"""
# =========================================
#  Part 1: Story Effects & Definitions
# =========================================


def effect_awaken_magic(state):
    state["magic_awakened"] = True


def effect_gain_parseltongue(state):
    state["has_parseltongue"] = True


def effect_gain_ron(state):
    state["has_ron"] = True


def effect_gain_malfoy(state):
    state["has_malfoy"] = True


def effect_set_gryffindor(state):
    state["house"] = "Gryffindor"
    state["intelligence"] = "Normal"


def effect_set_slytherin(state):
    state["house"] = "Slytherin"
    state["intelligence"] = "High"


def effect_set_ravenclaw(state):
    state["house"] = "Ravenclaw"
    state["intelligence"] = "High"


def effect_gain_potion_bonus(state):
    state["has_potion_bonus"] = True


def effect_gain_hermione(state):
    state["has_hermione"] = True


def effect_gain_dark_intel(state):
    state["has_dark_intel"] = True

# =========================================
#  Part 2: Core Logic Functions (Moved from main.py)
# =========================================


def create_initial_state():
    return {
        "house": None,
        "magic_awakened": False,
        "has_parseltongue": False,
        "intelligence": "Normal",  # Normal / High
        "has_potion_bonus": False,
        "has_dark_intel": False,
        "has_ron": False,
        "has_hermione": False,
        "has_malfoy": False,
    }


def get_node(nodes, node_id):
    return nodes.get(node_id)


def apply_choice(choice, state, nodes):
    """
    Updates state and returns the next node.
    """
    # 1. Execute Side Effects: Modify player attributes (e.g., add items, change House).
    if choice.get("effect"):
        choice["effect"](state)

    # 2. Transition: Determine the next story node. Returns None if the game ends.
    next_id = choice.get("next_id")

    if next_id is None:
        return None  # End of game

    return get_node(nodes, next_id)


def get_story():
    return build_story()

# =========================================
#  Part 3: Story Content (Nodes)
# =========================================


def build_story():
    """
    Constructs the story graph.
    Each node represents a scene and contains:
    - id: Unique identifier
    - text: Narrative content
    - choices: List of options (dictionary with text, result, next_id, condition, effect)
    """
    nodes = {}

    # --- Chapter 1 ---
    nodes["CH1"] = {
        "id": "CH1",
        "text": (
            "[Chapter 1: The Vanishing Glass] \n"
            "Dudley shoves you aside. A large snake quietly watches you inside the enclosure."
        ),
        "choices": [
            {
                "text": "Glare at the glass, imagining it vanishing.",
                "result": "The glass disappears! Your hidden magic awakens: [Magic Awakened]",
                "next_id": "CH2",
                "effect": effect_awaken_magic,
            },
            {
                "text": "Swallow your anger and walk away.",
                "result": "[BAD END] You suppress your gift and live an ordinary life.",
                "next_id": None,
            },
            {
                "text": "Hiss softly and try talking to the snake.",
                "result": "The snake responds! You gain a rare skill: [Parseltongue].",
                "next_id": "CH2",
                "effect": effect_gain_parseltongue,
            },
        ],
    }

    # --- Chapter 2 ---
    nodes["CH2"] = {
        "id": "CH2",
        "text": (
            "[Chapter 2: The Keeper of Keys] \n"
            "Hagrid bursts through the door and hands you a birthday cake."
        ),
        "choices": [
            {
                "text": "Eat the cake and ask about your past.",
                "result": "You learn that your parents were heroes murdered by Voldemort.",
                "next_id": "CH3",
            },
            {
                "text": "Refuse to believe in magic.",
                "result": "[BAD END] Hagrid leaves in disappointment. You missed your chance.",
                "next_id": None,
            },
        ],
    }

    # --- Chapter 3 ---
    nodes["CH3"] = {
        "id": "CH3",
        "text": (
            "[Chapter 3: The Hogwarts Express] \n"
            "Ron is looking for a seat. Malfoy appears and tries to provoke you."
        ),
        "choices": [
            {
                "text": "Share sweets with Ron and ignore Malfoy.",
                "result": "You and Ron become friends.",
                "next_id": "CH4",
                "effect": effect_gain_ron,
            },
            {
                "text": "Accept Malfoy's handshake.",
                "result": "You and Malfoy become friends. Ron leaves, disappointed.",
                "next_id": "CH4",
                "effect": effect_gain_malfoy,
            },
            {
                "text": "Ignore everyone and read alone.",
                "result": "You choose solitude.",
                "next_id": "CH4",
            },
        ],
    }

    # --- Chapter 4 ---
    nodes["CH4"] = {
        "id": "CH4",
        "text": (
            "[Chapter 4: The Sorting Hat] \n"
            "The Sorting Hat is placed on your head."
        ),
        "choices": [
            {
                "text": "'Not Slytherin... please not Slytherin!'",
                "result": "You are sorted into [Gryffindor]. (Intel: Normal)",
                "next_id": "CH5",
                "effect": effect_set_gryffindor,
            },
            {
                "text": "'I want power and fame.'",
                "result": "You are sorted into [Slytherin]. (Intel: High)",
                "next_id": "CH5",
                "effect": effect_set_slytherin,
            },
            {
                "text": "'I value wisdom above all.'",
                "result": "You are sorted into [Ravenclaw]. (Intel: High)",
                "next_id": "CH5",
                "effect": effect_set_ravenclaw,
            },
        ],
    }

    # --- Chapter 5 ---
    nodes["CH5"] = {
        "id": "CH5",
        "text": (
            "[Chapter 5: The Potions Master] \n"
            "Snape calls your name and mocks you in front of the class."
        ),
        "choices": [
            {
                "text": "Honestly admit you don't know.",
                "result": "Gryffindor loses points.",
                "next_id": "CH6",
                "condition": "is_gryffindor"
            },
            {
                "text": "Talk back: 'Why don't you ask Hermione?'",
                "result": "You get detention for your cheek.",
                "next_id": "CH6",
            },
            {
                "text": "Speak to Snape after class (Show Talent).",
                "result": "Snape is impressed and teaches you advanced skills. [Potion Bonus Obtained]",
                "next_id": "CH6",
                "effect": effect_gain_potion_bonus,
                "condition": "is_slytherin_or_ravenclaw",
            },
        ],
    }

    # --- Chapter 6 ---
    nodes["CH6"] = {
        "id": "CH6",
        "text": (
            "[Chapter 6: The Midnight Duel] \n"
            "You stand before a locked door in the forbidden corridor."
        ),
        "choices": [
            {
                "text": "Use 'Alohomora' to unlock the door.",
                "result": "The door opens, revealing a three-headed dog.",
                "next_id": "CH7",
            },
            {
                "text": "Panic and try to flee.",
                "result": "[BAD END] You are caught by Filch and expelled.",
                "next_id": None,
            },
        ],
    }

    # --- Chapter 7 ---
    nodes["CH7"] = {
        "id": "CH7",
        "text": (
            "[Chapter 7: The Troll] \n"
            "A troll is in the castle. Hermione is trapped in the bathroom."
        ),
        "choices": [
            {
                "text": "Rush to save Hermione!",
                "result": "You defeat the troll. You also make friends with Hermione.",
                "next_id": "CH8",
                "effect": effect_gain_hermione,
                "condition": "is_gryffindor_or_ravenclaw",
            },
            {
                "text": "Run away to find a teacher.",
                "result": "[BAD END] It was too late. Hermione is badly injured and leaves school.",
                "next_id": None,
                "condition": "is_gryffindor_or_ravenclaw",
            },
            {
                "text": "Spy on Snape (Ignore the Troll).",
                "result": "You see Snape's leg wound. Hermione dropped out of school.",
                "next_id": "CH8",
                "condition": "is_slytherin",
            },
            {
                "text": "Disobey Malfoy and save Hermione.",
                "result": "You save her, but your own House ostracizes you.",
                "next_id": "CH8",
                "effect": effect_gain_hermione,
                "condition": "is_slytherin",
            },
        ],
    }

    # --- Chapter 8 ---
    nodes["CH8"] = {
        "id": "CH8",
        "text": (
            "[Chapter 8: The Forbidden Forest] \n"
            "A dark figure is drinking unicorn blood."
        ),
        "choices": [
            {
                "text": "Freeze and wait for help.",
                "result": "Firenze the centaur saves you.",
                "next_id": "CH9_1",
            },
            {
                "text": "Listen to the whispers (Parseltongue).",
                "result": "You realize it is Voldemort and learn his weakness. [Intel Obtained]",
                "next_id": "CH9_1",
                "effect": effect_gain_dark_intel,
                "condition": "has_parseltongue",
            },
            {
                "text": "Attack or Run blindly.",
                "result": "[BAD END] The figure kills you instantly.",
                "next_id": None,
            },
        ],
    }

    # Chapter 9 Logic: Survival depends on having a teammate (Ron) or High Intelligence.
    # --- Chapter 9 Part 1 (Chess) ---
    nodes["CH9_1"] = {
        "id": "CH9_1",
        "text": (
            "[Chapter 9 Part 1: Wizard's Chess] \n"
            "A giant chessboard blocks your path."
        ),
        "choices": [
            # 1. Has Ron -> Win
            {
                "text": "Let Ron sacrifice himself to win.",
                "result": "Ron falls, but you win the game.",
                "next_id": "CH9_2",
                "condition": "has_ron",
            },
            # 2. No Ron, High Intel -> Win
            {
                "text": "Play the game yourself (High Intel).",
                "result": "Using your superior intellect, you barely manage to win.",
                "next_id": "CH9_2",
                "condition": "no_ron_high_intel",
            },
            # 3. No Ron, Normal Intel -> Lose
            {
                "text": "Play the game yourself.",
                "result": "[BAD END] You are not good enough at chess and get checkmated (crushed).",
                "next_id": None,
                "condition": "no_ron_normal_intel",
            },
            # 4. Cheat -> Die
            {
                "text": "Try to cheat.",
                "result": "[BAD END] The enchanted pieces turn on you.",
                "next_id": None,
                "condition": "no_ron",
            },
        ],
    }

    # --- Chapter 9 Part 2 (Potions) ---
    nodes["CH9_2"] = {
        "id": "CH9_2",
        "text": (
            "[Chapter 9 Part 2: The Potions Fire] \n"
            "Seven bottles, black flames. A logic puzzle."
        ),
        "choices": [
            # 1. Has Hermione -> Win
            {
                "text": "Let Hermione solve the riddle.",
                "result": "Hermione solves it instantly.",
                "next_id": "CH10",
                "condition": "has_hermione",
            },
            # 2. No Hermione, Potion Bonus -> Win
            {
                "text": "Analyze the smell (Potion Bonus).",
                "result": "You identify the antidote thanks to Snape's training.",
                "next_id": "CH10",
                "condition": "no_hermione_potion_bonus",
            },
            # 3. No Hermione -> Die
            {
                "text": "Drink a random bottle.",
                "result": "[BAD END] You drank poison.",
                "next_id": None,
                "condition": "no_hermione",
            },
        ],
    }

    # Chapter 10 Logic: Contains multiple endings based on House and specific items/skills.
    # --- Chapter 10 (Ending) ---
    nodes["CH10"] = {
        "id": "CH10",
        "text": (
            "[Chapter 10: The Man with Two Faces] \n"
            "Quirrell removes his turban. Voldemort commands him to seize the Stone."
        ),
        "choices": [
            # True End (Gryffindor)
            {
                "text": "'I will never join you!'",
                "result": "[TRUE END] Love protects you. Gryffindor wins the House Cup.",
                "next_id": None,
                "condition": "is_gryffindor",
            },
            # Bad End (Gryffindor/Ravenclaw)
            {
                "text": "Hand over the Stone.",
                "result": "[BAD END - Darkness Falls] Voldemort returns.",
                "next_id": None,
                "condition": "is_gryffindor_or_ravenclaw",
            },
            # Villain End (Slytherin)
            {
                "text": "'Teach me Dark Magic.' (Join him)",
                "result": "[VILLAIN END] You become a powerful Death Eater.",
                "next_id": None,
                "condition": "is_slytherin",
            },
            # Rival End (Slytherin)
            {
                "text": "'I belong to no one!' (Betray him)",
                "result": "[RIVAL END] You take the Stone for yourself.",
                "next_id": None,
                "condition": "is_slytherin",
            },
            # Secret End (Skill + Intel)
            {
                "text": "[Parseltongue] 'Stop. Don't touch him.'",
                "result": "[SECRET END] You disrupt Voldemort using his own language and weakness.",
                "next_id": None,
                #  Hidden Path: Requires both Parseltongue (CH1) and Dark Intel (CH8).
                "condition": "secret_end_available",
            },
        ],
    }

    return nodes, "CH1"
