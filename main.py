"""main.py
游戏逻辑引擎（简单版本），不直接写剧情内容。
- 用 dict 存状态和剧情
- 剧情数据放在 story_data.build_story 里
"""


# ------------ 游戏状态（用 dict 存）------------
def create_initial_state():
    return {
        "house": None,
        "has_parseltongue": False,
        "magic_awakened": False,
    }


# ------------ 引擎相关的基础函数 ------------
def get_node(nodes, node_id):
    return nodes[node_id]


def apply_choice(choice, state, nodes):
    """根据选项更新状态，并返回下一个节点（或 None 表示结束）。"""
    if choice.get("effect") is not None:
        choice["effect"](state)

    next_id = choice.get("next_id")
    if next_id is None:
        return None
    return get_node(nodes, next_id)


""" 剧情数据现在放在 story_data.py 里 """
from story_data import build_story


# ------------ 对外接口：给 turtle 或其他文件用 ------------
def get_story():
    """返回 (nodes, start_id)，其他文件只需要调用这个函数。"""
    return build_story()


""" 简单命令行试玩 / 或作为 GUI 入口 """


if __name__ == "__main__":
    # 直接启动 Turtle GUI（test_gui.py 中的 run_gui 會自行從 main 取得故事和狀態）
    from test_gui import run_gui

    run_gui()
