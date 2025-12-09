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


# ------------ 简单命令行试玩 ------------
if __name__ == "__main__":
    nodes, start_id = build_story()
    state = create_initial_state()
    node = get_node(nodes, start_id)

    while True:
        print("\n--------------------")
        print(node["text"])
        print("--------------------")

        for i, choice in enumerate(node["choices"], start=1):
            print(f"{i}. {choice['text']}")

        raw = input("Please enter your choice(1/2/3...):")
        try:
            idx = int(raw) - 1
            choice = node["choices"][idx]
        except (ValueError, IndexError):
            print("Wrong input. Try again")
            continue


        next_node = apply_choice(choice, state, nodes)
        # 新增：如果有結果描述，先打印出來
        if "result" in choice and choice["result"]:
            print("\nresult:", choice["result"])

        if next_node is None:
            print("\n=== Game over ===")
            print("Current state:", state)
            break
        else:
            node = next_node