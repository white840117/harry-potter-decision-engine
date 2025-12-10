"""story_data.py
专门放剧情数据。结构和 main.py 一样：
- build_story() 返回 (nodes, start_id)
"""

# 下面这些函數，用來修改 state
# 和 main.py 裡的 create_initial_state 對應起來用就行


def effect_awaken_magic(state):
    # 玩家覺醒魔力：【魔力覺醒】
    state["magic_awakened"] = True


def effect_gain_parseltongue(state):
    # 玩家獲得技能：【爬說嘴 (Parseltongue)】
    state["has_parseltongue"] = True


def effect_gain_ron(state):
    # 獲得好友 Ron
    state["has_ron"] = True

def effect_gain_malfoy(state):
    # 與馬份結盟（這裡用一個簡單的標記）
    state["has_malfoy"] = True


def effect_set_gryffindor(state):
    # 分院到葛來分多，智力普通，和 Ron/Hermione 成為朋友
    state["house"] = "Gryffindor"
    state["intelligence"] = "Normal"
    state["has_ron"] = True
    state["has_hermione"] = True


def effect_set_slytherin(state):
    # 分院到史萊哲林，智力高，暫無 Gryffindor 朋友
    state["house"] = "Slytherin"
    state["intelligence"] = "High"
    state["has_ron"] = False
    state["has_hermione"] = False


def effect_set_ravenclaw(state):
    # 分院到雷文克勞，智力高，先不設置好友
    state["house"] = "Ravenclaw"
    state["intelligence"] = "High"


def effect_gain_potion_bonus(state):
    # 取得魔藥學加成
    state["has_potion_bonus"] = True


def effect_gain_hermione(state):
    # 妙麗加入隊伍
    state["has_hermione"] = True


def effect_gain_dark_intel(state):
    # 獲得黑魔王的弱點情報
    state["has_dark_intel"] = True


def build_story():
    """返回 (nodes, start_id)。nodes 里面存所有章节。"""
    nodes = {}

    # 第一章：爬蟲館的意外 (The Vanishing Glass) – now in English
    nodes["CH1"] = {
        "id": "CH1",
        "text": (
            "[Chapter 1: The Vanishing Glass] \n"
            "Scene: Dudley shoves you aside and presses his face against the glass. "
            "Inside the enclosure, a large snake quietly watches you."
        ),
        "choices": [
            {
                # Get angry at the glass -> magic awakens -> go to Chapter 2
                "text": "[Choice A] Glare at the glass, imagining it vanishing.",
                "result": "The glass suddenly disappears and Dudley falls into the water.\n"
                           "Your hidden magic awakens: [Magic Awakened].",
                "next_id": "CH2",
                "effect": effect_awaken_magic,
            },
            {
                # BAD END: a completely ordinary life, game ends here
                "text": "[Choice B] Swallow your anger and quietly walk away.",
                "result": "You suppress your gift and live an ordinary life under the stairs.",
                "next_id": None,   # 沒有下一章，結局
                "effect": None,
            },
            {
                # Parseltongue -> gain skill Parseltongue -> go to Chapter 2
                "text": "[Choice C] Hiss softly and try talking to the snake.",
                "result": "The snake responds: 'Brazil… that's my home.'\n"
                           "You gain a rare skill: [Parseltongue].",
                "next_id": "CH2",
                "effect": effect_gain_parseltongue,
            },
        ],
    }

    # 第二章：海格與信 (The Keeper of Keys) – now in English
    nodes["CH2"] = {
        "id": "CH2",
        "text": (
            "[Chapter 2: The Keeper of Keys] \n"
            "Scene: In the middle of a stormy night, Hagrid bursts through the door "
            "and hands you a slightly squashed birthday cake."
        ),
        "choices": [
            {
                # Normal route to Chapter 3
                "text": "[Choice A] Eat the cake and ask about your past.",
                "result": "You learn that your parents were heroes, murdered by Voldemort.",
                "next_id": "CH3",   # 按劇情：跳轉第三章
                "effect": None,
            },
            {
                # BAD END: miss the opportunity
                "text": "[Choice B] Refuse to believe in magic.",
                "result": "Hagrid leaves in disappointment, and you lose your chance to attend Hogwarts.",
                "next_id": None,
                "effect": None,
            },
        ],
    }

    # 第三章：火車上的社交 (The Hogwarts Express) – now in English
    nodes["CH3"] = {
        "id": "CH3",
        "text": (
            "[Chapter 3: The Hogwarts Express] \n"
            "Scene: On the Hogwarts Express. Ron enters the compartment looking for a seat, "
            "and soon afterward Malfoy appears, trying to provoke you."
        ),
        "choices": [
            {
                "text": "[Choice A] Share your sweets with Ron and ignore Malfoy.",
                "result": "You and Ron quickly become good friends.",
                "next_id": "CH4",
                "effect": effect_gain_ron,
            },
            {
                "text": "[Choice B] Look down on Ron and accept Malfoy's handshake.",
                "result": "You side with Malfoy instead; Ron leaves, hurt and disappointed.",
                "next_id": "CH4",
                "effect": effect_gain_malfoy,
            },
            {
                "text": "[Choice C] Ignore everyone and quietly read your book alone.",
                "result": "You choose solitude and become a quiet observer of others.",
                "next_id": "CH4",
                "effect": None,
            },
        ],
    }

    # 第四章：分類帽的決斷 (The Sorting Hat) – now in English
    nodes["CH4"] = {
        "id": "CH4",
        "text": (
            "[Chapter 4: The Sorting Hat] \n"
            "The Sorting Hat is placed on your head, whispering as it peers into your mind."
        ),
        "choices": [
            {
                "text": "[Choice A] 'Not Slytherin… please not Slytherin!' (Courage)",
                "result": "You are sorted into [Gryffindor]. [Intelligence = Normal].",
                "next_id": "CH5",
                "effect": effect_set_gryffindor,
            },
            {
                "text": "[Choice B] 'I want power and fame - make me strong.' (Ambition)",
                "result": "You are sorted into [Slytherin]. [Intelligence = High].",
                "next_id": "CH5",
                "effect": effect_set_slytherin,
            },
            {
                "text": "[Choice C] 'I value wisdom above all.' (Wisdom)",
                "result": "You are sorted into [Ravenclaw]. [Intelligence = High].",
                "next_id": "CH5",
                "effect": effect_set_ravenclaw,
            },
        ],
    }

    # 第五章：魔藥學的刁難 (The Potions Master) – now in English
    nodes["CH5"] = {
        "id": "CH5",
        "text": (
            "[Chapter 5: The Potions Master] \n"
            "Scene: In Snape's potions class, he calls your name and clearly picks on you."
        ),
        "choices": [
            {
                "text": "[Choice A] Honestly admit you don't know the answer.",
                "result": "Gryffindor loses points, and students from other houses simply stare at you.",
                "next_id": "CH6",
                "effect": None, #文本和图片不能写死格兰芬多扣分-sovled
                "condition":"is_gryffindor"
            },
            {
                "text": "[Choice B] Talk back: 'Why don't you ask Hermione instead?'",
                "result": "You are given detention and miss a chance to learn properly.",
                "next_id": "CH6",
                "effect": None,
                "condition": "is_gryffindor_or_ravenclaw",
            },
            {
                "text": "[Choice C] Speak to Snape after class and demonstrate your talent. (Slytherin only)",
                "result": "Impressed by your ambition, Snape secretly teaches you advanced potion skills.",
                "next_id": "CH6",
                "effect": effect_gain_potion_bonus,
                "condition": "is_slytherin",
            },
        ],
    }

    # 第六章：午夜決鬥 (The Midnight Duel) – now in English
    nodes["CH6"] = {
        "id": "CH6",
        "text": (
            "[Chapter 6: The Midnight Duel] \n"
            "Scene: You and your friends have accidentally wandered into the third-floor "
            "forbidden corridor and now stand before a locked door."
        ),
        "choices": [
            {
                "text": "[Choice A] Use 'Alohomora' to unlock the door.",
                "result": "The door swings open, revealing a massive three-headed dog guarding a trapdoor.",
                "next_id": "CH7",
                "effect": None,
            },
            {
                "text": "[Choice B] Panic, surrender, or try to flee.",
                "result": "You are caught by the school and expelled. [BAD END - Expelled].",
                "next_id": None,
                "effect": None,
            },
        ],
    }

    # 第七章：萬聖節巨怪 (The Troll) – now in English
    nodes["CH7"] = {
        "id": "CH7",
        "text": (
            "[Chapter 7: The Troll] \n"
            "A troll has broken into the castle, and Hermione is still alone in the girls' bathroom. "
            "You have to decide what to do."
        ),
        "choices": [
            {
                "text": "[Case 1: Gryffindor / Ravenclaw] [Choice A] Rush to save Hermione and attack the troll!",
                "result": "You and Ron defeat the troll together. The 'Golden Trio' bond is formed, "
                           "and Hermione joins your party.",
                "next_id": "CH8",
                "effect": effect_gain_hermione,
                "condition": "is_gryffindor_or_ravenclaw",
            },
            {
                "text": "[Case 1: Gryffindor / Ravenclaw] [Choice B] Run away to find a teacher.",
                "result": "By the time help arrives, it's too late. Hermione is badly injured and leaves school. "
                           "[BAD END - Friendship Broken].",
                "next_id": None,
                "effect": None,
                "condition": "is_gryffindor_or_ravenclaw",
            },
            {
                "text": "[Case 2: Slytherin] [Choice A] Follow Malfoy's suggestion and spy on Snape instead.",
                "result": "You witness the wound on Snape's leg, but Hermione later leaves school. "
                           "You become a cold lone wolf.",
                "next_id": "CH8",
                "effect": None,
                "condition": "is_slytherin",
            },
            {
                "text": "[Case 2: Slytherin] [Choice B] Disobey Malfoy and go rescue Hermione instead.",
                "result": "You save Hermione, but Slytherins ostracize you. Hermione still isn’t sure she can trust you.",
                "next_id": "CH8",
                "effect": effect_gain_hermione,
                "condition": "is_slytherin",
            },
        ],
    }

    # 第八章：禁忌森林 (The Forbidden Forest) – now in English
    nodes["CH8"] = {
        "id": "CH8",
        "text": (
            "[Chapter 8: The Forbidden Forest] \n"
            "You enter the Forbidden Forest and encounter a dark figure drinking unicorn blood."
        ),
        "choices": [
            {
                "text": "[Choice A] Freeze in place and wait for help.",
                "result": "The centaur Firenze arrives just in time to save you and hints that Voldemort is returning.",
                "next_id": "CH9_1",
                "effect": None,
            },
            {
                "text": "[Hidden Choice B] (Requires Parseltongue) Listen carefully to the dark figure's whispers.",
                "result": "You understand the snake-like hissing and realize it is a weakened Voldemort. "
                           "You obtain [Intel: Voldemort's Weakness].",
                "next_id": "CH9_1",
                "effect": effect_gain_dark_intel,
                "condition": "has_parseltongue",
            },
            {
                "text": "[Choice C] Attack the figure or turn and run blindly.",
                "result": "You confront the dark figure head-on and are killed. [BAD END - Death].",
                "next_id": None,
                "effect": None,
            },
        ],
    }

    # 第九章 Part 1：巫師棋 (Wizard's Chess) – now in English
    nodes["CH9_1"] = {
        "id": "CH9_1",
        "text": (
            "[Chapter 9 Part 1: Wizard's Chess] \n"
            "You arrive at a gigantic wizard's chessboard and must win the game to advance."
        ),
        "choices": [
            {
                "text": "[Case 1: With Ron] [Choice A] Accept Ron's plan to sacrifice himself.",
                "result": "Ron is knocked out as a chess piece, and you move on in tears but victorious.",
                "next_id": "CH9_2",
                "effect": None,
                "condition": "has_ron",
            },
            {
                "text": "[Case 2: Without Ron] [Choice A] Play the game yourself, sacrificing pieces.",
                "result": "If [Intelligence = High], you barely manage to win; if not, you lose the battle.",
                "next_id": "CH9_2",  # 之後可在 main 中根據智力判定是否 BAD END
                "effect": None,
                "condition": "no_ron",
            },
            {
                "text": "[Case 2: Without Ron] [Choice B] Try to cheat.",
                "result": "You break the rules, and the enchanted pieces turn on you. [BAD END - Crushed].",
                "next_id": None,
                "effect": None,
                "condition": "no_ron",
            },
        ],
    }

    # 第九章 Part 2：火焰與魔藥 (The Potions Fire) – now in English
    nodes["CH9_2"] = {
        "id": "CH9_2",
        "text": (
            "[Chapter 9 Part 2: The Potions Fire] \n"
            "Black flames block your path, and seven bottles of potion sit on a table before you."
        ),
        "choices": [
            {
                "text": "[Case 1: With Hermione] Hermione calmly reasons through the riddle and points out the correct bottle.",
                "result": "With Hermione's help, you safely walk through the black flames.",
                "next_id": "CH10",
                "effect": None,
                "condition": "has_hermione",
            },
            {
                "text": "[Case 2: Without Hermione] [Choice A] Pick a random bottle and drink it.",
                "result": "You gamble with your life and lose. [BAD END - Poisoned].",
                "next_id": None,
                "effect": None,
                "condition": "no_hermione",
            },
            {
                "text": "[Case 2: Without Hermione] [Hidden Choice B] (Requires Potions Bonus) Analyze the smell carefully.",
                "result": "You recall Snape's lessons and manage to identify the antidote.",
                "next_id": "CH10",
                "effect": None,
                "condition": "no_hermione_and_potion_bonus",
            },
        ],
    }

    # 第十章：最終決戰 (The Man with Two Faces) – now in English
    nodes["CH10"] = {
        "id": "CH10",
        "text": (
            "[Chapter 10: The Man with Two Faces] \n"
            "You now face the combined threat of Quirrell and Voldemort. Your fate is about to be decided."
        ),
        "choices": [
            {
                "text": "[Gryffindor Route] [Choice A] 'I will never join you!' (Defiance)",
                "result": "[TRUE END - The Legend Begins] Your mother's love protects you, "
                           "and Gryffindor wins the House Cup.",
                "next_id": None,
                "effect": None,
                "condition": "is_gryffindor",
            },
            {
                "text": "[Gryffindor Route] [Choice B] Hand over the Stone.",
                "result": "[BAD END - Darkness Falls] Voldemort regains his full strength "
                           "and the world is plunged into darkness.",
                "next_id": None,
                "effect": None,
                "condition": "is_gryffindor_or_ravenclaw",
            },
            {
                "text": "[Slytherin Route] [Choice A] 'Teach me Dark Magic and the Stone is yours.' (Join)",
                "result": "[VILLAIN END - The Dark Lord's Apprentice] You become one of the most powerful Death Eaters ever.",
                "next_id": None,
                "effect": None,
                "condition": "is_slytherin",
            },
            {
                "text": "[Slytherin Route] [Choice B] 'You're too weak. I belong to no one!' (Betrayal)",
                "result": "[RIVAL END - A New Dark Lord] You destroy Quirrell and leave with the Stone as a new, third power.",
                "next_id": None,
                "effect": None,
                "condition": "is_slytherin",
            },
            {
                "text": "[Special Case] [Hidden Choice C] Use Parseltongue on Quirrell: 'Stop. Don't touch him.'",
                "result": "[SECRET END - Cunning Victory] You use your intel and Parseltongue to disrupt Voldemort "
                           "and win through cunning rather than brute force.",
                "next_id": None,
                "effect": None,
                "condition": "secret_end_available",
            },
        ],
    }

    start_id = "CH1"
    return nodes, start_id