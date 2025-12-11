"""main.py
游戏逻辑引擎（简单版本），不直接写剧情内容。
- 用 dict 存状态和剧情
- 剧情数据放在 story_data.build_story 里
"""


# ------------ 游戏状态（用 dict 存）------------
def create_initial_state():
    """初始化玩家狀態。這裡對齊 test 1.py 裡的 player 結構（精簡版）。"""
    return {
        # 基本屬性
        "house": None,                 # Gryffindor / Slytherin / Ravenclaw
        "magic_awakened": False,       # 是否魔力覺醒
        "has_parseltongue": False,     # 是否會爬說嘴

        # 能力與標記（對應原本的 stats / skills / intel / friends）
        "intelligence": "Normal",     # "Normal" 或 "High"
        "has_potion_bonus": False,     # 是否有魔藥加成
        "has_dark_intel": False,       # 是否掌握黑魔王情報
        "has_ron": False,              # 是否與 Ron 同行
        "has_hermione": False,         # 是否與 Hermione 同行
        "has_malfoy": False,           # 是否與 Malfoy 結盟
    }


# ------------ 引擎相关的基础函数 ------------
def get_node(nodes, node_id):
    return nodes[node_id]


def apply_choice(choice, state, nodes, current_node_id=None):
    """根据选项更新状态，并返回下一个节点（或 None 表示结束）。

    current_node_id:
        當前章節 ID，用於需要額外邏輯判斷時（例如 ch9/ch10）。
    """

    # 1. 先執行基礎 effect（如果 story_data 有綁定）
    if choice.get("effect") is not None:
        choice["effect"](state)

    # 2. 先拿到選項上標記的 next_id
    next_id = choice.get("next_id")

    # 3. 根據目前章節與狀態，做進一步邏輯跳轉（對應 handle_logic_jump）
    logical_next_id = _handle_logic_jump(next_id, state)

    # 4. 如果邏輯判定給了新的章節，就覆蓋；否則仍用原本 next_id
    final_next_id = logical_next_id if logical_next_id is not None else next_id

    if final_next_id is None:
        return None
    return get_node(nodes, final_next_id)


def _handle_logic_jump(next_step, state):
    """處理複雜的章節跳轉邏輯。

    這是從 test 1.py 的 handle_logic_jump 改寫而來，
    但改成使用 state dict，而不是全域的 player。
    """
    if next_step == "logic_check_ch9_1":
        # 是否有 Ron 一起下棋
        if state.get("has_ron"):
            return "ch9_part1_ron"
        else:
            return "ch9_part1_solo"

    if next_step == "logic_check_ch9_solo_result":
        # 單人棋局的結果由智力決定
        if state.get("intelligence") == "High":
            return "logic_check_ch9_2"
        else:
            return "bad_end_6"

    if next_step == "logic_check_ch9_2":
        # 第二階段：是否有 Hermione 幫忙
        if state.get("has_hermione"):
            return "ch9_part2_hermione"
        else:
            return "ch9_part2_solo"

    if next_step == "logic_check_ch10":
        # 最終章：史萊哲林與其他學院分線
        if state.get("house") == "Slytherin":
            return "ch10_slytherin"
        else:
            return "ch10_gryffindor"

    # 其餘情況：保持原樣（不做特別邏輯處理）
    return None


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

# Todo:
# 1.梳理每个choice逻辑是否正确
# 2.文本框背景、文本字体颜色调整- kinda solved
# 3.文本换行处理- solved（无太长文本）
# 4.插入所有图片
# 5.结束画面处理- kinda solved
# 6.所有文本确认（提示词删除）- partially
# 7.coding englishlize
# 8.CH9-Choice B 没有写good end、bad end过场text，且需要再编写逻辑
# 9.选择里的Choice A/B/C文本是否保留，如保留CH78910要确认顺序是否对（有的学院可能开始就是Choice B）