"""story_data.py
专门放剧情数据。结构和 main.py 一样：
- build_story() 返回 (nodes, start_id)
"""

# 下面这两个函数，用来修改 state
# 和 main.py 里的 create_initial_state 对应起来用就行

def effect_awaken_magic(state):
    # 玩家觉醒魔力：【魔力覺醒】
    state["magic_awakened"] = True


def effect_gain_parseltongue(state):
    # 玩家获得技能：【爬說嘴 (Parseltongue)】
    state["has_parseltongue"] = True


def build_story():
    """返回 (nodes, start_id)。nodes 里面存所有章节。"""
    nodes = {}

    # 第一章：爬蟲館的意外 (The Vanishing Glass)
    nodes["CH1"] = {
        "id": "CH1",
        "text": (
            "【第一章：爬蟲館的意外 (The Vanishing Glass)】\n"
            "場景：達力把你推開，趴在玻璃上。蟒蛇正看著你。"
        ),
        "choices": [
            {
                # 憤怒盯玻璃 -> 魔力覺醒 -> 跳轉第二章
                "text": "[選項 A] 憤怒地盯著玻璃，想像它消失。",
                "result": "玻璃消失，達力落水。\n你的魔力被喚醒：【魔力覺醒】。",
                "next_id": "CH2",
                "effect": effect_awaken_magic,
            },
            {
                # BAD END：平凡結局，遊戲在這裡結束
                "text": (
                    "[選項 B] 忍氣吞聲，默默走開。"
                ),
                "result": "你壓抑了天賦，一生都在樓梯下的儲藏室度過。",
                "next_id": None,   # 沒有下一章，結局
                "effect": None,
            },
            {
                # 爬說嘴 -> 技能 Parseltongue -> 跳轉第二章
                "text": "[選項 C] 試著用嘶嘶聲跟蛇說話。",
                "result": "蛇回應：「巴西，那是我的故鄉。」\n你獲得技能：【爬說嘴 (Parseltongue)】。",
                "next_id": "CH2",
                "effect": effect_gain_parseltongue,
            },
        ],
    }

    # 第二章：海格與信 (The Keeper of Keys)
    nodes["CH2"] = {
        "id": "CH2",
        "text": (
            "【第二章：海格與信 (The Keeper of Keys)】\n"
            "場景：暴風雨夜，海格撞門而入，遞給你一塊壓扁的蛋糕。"
        ),
        "choices": [
            {
                # 正常通往第三章
                "text": "[選項 A] 吃蛋糕，詢問身世。",
                "result": "你得知父母是被佛地魔殺害的英雄。",
                "next_id": "CH3",   # 按劇情：跳轉第三章
                "effect": None,
            },
            {
                # BAD END：錯失良機
                "text": (
                    "[選項 B] 拒絕相信魔法。"
                ),
                "result": "海格離開，你失去了入學資格。",
                "next_id": None,
                "effect": None,
            },
        ],
    }

    # TODO：在這裡繼續補 CH3, CH4 ... （結構照著 CH1、CH2 複製即可）

    start_id = "CH1"
    return nodes, start_id