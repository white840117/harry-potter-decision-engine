"""story_data.py
专门放剧情数据。结构和 main.py 一样：
- build_story() 返回 (nodes, start_id)
"""

# 下面这两个函数，用来修改 state
# 和 main.py 里的 create_initial_state 对应起来用就行

def effect_awaken_magic(state):
    # 玩家觉醒魔法
    state["magic_awakened"] = True


def effect_gain_parseltongue(state):
    # 玩家获得会说蛇语的能力
    state["has_parseltongue"] = True


def build_story():
    """返回 (nodes, start_id)。nodes 里面存所有章节。"""
    nodes = {}

    # CHAPTER 1
    nodes["CH1"] = {
        "id": "CH1",
        "text": (
            "CHAPTER 1: The Vanishing Glass\n"
            "Dudley shoves you aside and presses his face against the glass.\n"
            "The python is looking straight at you."
        ),
        "choices": [
            {
                "text": "[A] Stare at the glass angrily, imagining it vanishing.",
                "next_id": "CH2",
                "effect": effect_awaken_magic,      # 选择 A，会修改 state
            },
            {
                "text": "[B] Swallow your anger and walk away silently. [BAD END]",
                "next_id": None,                    # None 表示没有下一个节点，游戏结束
                "effect": None,                     # 不改状态
            },
            {
                "text": "[C] Try speaking to the snake in a hiss.",
                "next_id": "CH2",
                "effect": effect_gain_parseltongue, # 选择 C，获得蛇语
            },
        ],
    }

    # CHAPTER 2（先简单写，后面你可以继续加 CH3、CH4...）
    nodes["CH2"] = {
        "id": "CH2",
        "text": (
            "CHAPTER 2: The Keeper of Keys\n"
            "Stormy night. Hagrid bursts in and hands you a crushed cake."
        ),
        "choices": [
            {
                "text": "[A] Eat the cake and ask about your background.",
                "next_id": None,   # 以后你写好 CH3，再把这里改成 'CH3'
                "effect": None,
            },
            {
                "text": "[B] Refuse to believe in magic. [BAD END - Missed Opportunity]",
                "next_id": None,
                "effect": None,
            },
        ],
    }

    start_id = "CH1"
    return nodes, start_id