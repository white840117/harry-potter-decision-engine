"""main.py
Core Logic Engine.
"""
from story_data import build_story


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
    # 1. Apply Effects
    if choice.get("effect"):
        choice["effect"](state)

    # 2. Get Next ID
    next_id = choice.get("next_id")

    if next_id is None:
        return None  # End of game

    return get_node(nodes, next_id)


def get_story():
    return build_story()


if __name__ == "__main__":
    from test_gui import run_gui

    run_gui()

# Todo:
# 1.梳理每个choice逻辑是否正确
# 2.文本框背景、文本字体颜色调整- kinda solved
# 3.文本换行处理- solved（无太长文本）
# 4.插入所有图片 (Done by John)
# 5.结束画面处理- kinda solved
# 6.所有文本确认（提示词删除）- partially
# 7.coding englishlize
# 8.CH9-Choice B 没有写good end、bad end过场text，且需要再编写逻辑 (Done by John)
# 9.选择里的Choice A/B/C文本是否保留，如保留CH78910要确认顺序是否对（有的学院可能开始就是Choice B） (A/B/C文本刪除 by John)
