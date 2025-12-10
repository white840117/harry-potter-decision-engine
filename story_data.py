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

    # 第三章：火車上的社交 (The Hogwarts Express)
    nodes["CH3"] = {
        "id": "CH3",
        "text": (
            "【第三章：火車上的社交 (The Hogwarts Express)】\n"
            "場景：霍格華茲特快車上。榮恩進來找座位，隨後馬份出現挑釁。"
        ),
        "choices": [
            {
                "text": "[選項 A] 請榮恩吃零食，無視馬份。",
                "result": "你與榮恩成為好友。",
                "next_id": "CH4",
                "effect": effect_gain_ron,
            },
            {
                "text": "[選項 B] 覺得榮恩寒酸，接受馬份的握手。",
                "result": "你與馬份結盟，榮恩受傷離開。",
                "next_id": "CH4",
                "effect": effect_gain_malfoy,
            },
            {
                "text": "[選項 C] 誰都不理，獨自看書。",
                "result": "你選擇獨來獨往，成為安靜的觀察者。",
                "next_id": "CH4",
                "effect": None,
            },
        ],
    }

    # 第四章：分類帽的決斷 (The Sorting Hat)
    nodes["CH4"] = {
        "id": "CH4",
        "text": (
            "【第四章：分類帽的決斷 (The Sorting Hat)】\n"
            "分類帽被戴在你頭上，正在低語評估你的內心。"
        ),
        "choices": [
            {
                "text": "[選項 A] 『不要史萊哲林！』(勇氣)",
                "result": "你被分入【葛來分多】。【智力 = 普通】。",
                "next_id": "CH5",
                "effect": effect_set_gryffindor,
            },
            {
                "text": "[選項 B] 『我要變得強大，讓我成名！』(野心)",
                "result": "你被分入【史萊哲林】。【智力 = 高】。",
                "next_id": "CH5",
                "effect": effect_set_slytherin,
            },
            {
                "text": "[選項 C] 『我想追求智慧。』(智慧)",
                "result": "你被分入【雷文克勞】。【智力 = 高】。",
                "next_id": "CH5",
                "effect": effect_set_ravenclaw,
            },
        ],
    }

    # 第五章：魔藥學的刁難 (The Potions Master)
    nodes["CH5"] = {
        "id": "CH5",
        "text": (
            "【第五章：魔藥學的刁難 (The Potions Master)】\n"
            "場景：石內卜課堂點名，他故意為難你。"
        ),
        "choices": [
            {
                "text": "[選項 A] 老實回答不知道。",
                "result": "葛來分多被扣分，其他學院學生則默默看著你。",
                "next_id": "CH6",
                "effect": None,
            },
            {
                "text": "[選項 B] 頂嘴：『為什麼不問妙麗？』",
                "result": "你被關禁閉，錯失了一次好好學習的機會。",
                "next_id": "CH6",
                "effect": None,
            },
            {
                "text": "[選項 C] 課後私下找石內卜展現天賦。(條件：史萊哲林)",
                "result": "你展現了對力量的渴望，石內卜破例指導你一點魔藥技巧。",
                "next_id": "CH6",
                "effect": effect_gain_potion_bonus,
                "condition": "is_slytherin",
            },
        ],
    }

    # 第六章：午夜決鬥 (The Midnight Duel)
    nodes["CH6"] = {
        "id": "CH6",
        "text": (
            "【第六章：午夜決鬥 (The Midnight Duel)】\n"
            "場景：你們誤入三樓禁區，正面對一扇鎖住的門。"
        ),
        "choices": [
            {
                "text": "[選項 A] 使用『阿羅哈美拉』開鎖。",
                "result": "門打開了，你們發現了鎮守密室的三頭犬。",
                "next_id": "CH7",
                "effect": None,
            },
            {
                "text": "[選項 B] 投降或逃跑失敗。",
                "result": "你被學校發現並遭到處分：[BAD END - 退學]。",
                "next_id": None,
                "effect": None,
            },
        ],
    }

    # 第七章：萬聖節巨怪 (The Troll)
    nodes["CH7"] = {
        "id": "CH7",
        "text": (
            "【第七章：萬聖節巨怪 (The Troll)】\n"
            "巨怪闖入城堡，妙麗還獨自在女廁裡。你必須做出選擇。"
        ),
        "choices": [
            {
                "text": "[情況 1：葛來分多 / 雷文克勞] [選項 A] 衝去救妙麗，插鼻孔！",
                "result": "你與榮恩合力打倒巨怪，【鐵三角羈絆】結成，妙麗加入隊伍。",
                "next_id": "CH8",
                "effect": effect_gain_hermione,
                "condition": "is_gryffindor_or_ravenclaw",
            },
            {
                "text": "[情況 1：葛來分多 / 雷文克勞] [選項 B] 逃跑找老師。",
                "result": "老師趕到時為時已晚，[BAD END - 友誼破裂] 妙麗重傷退學。",
                "next_id": None,
                "effect": None,
                "condition": "is_gryffindor_or_ravenclaw",
            },
            {
                "text": "[情況 2：史萊哲林] [選項 A] 聽馬份的話，去跟蹤石內卜。",
                "result": "你目擊石內卜腿上的傷口，妙麗退學，你成為冷酷的獨行俠。",
                "next_id": "CH8",
                "effect": None,
                "condition": "is_slytherin",
            },
            {
                "text": "[情況 2：史萊哲林] [選項 B] 違反馬份建議，去救妙麗。",
                "result": "你救下妙麗但被史萊哲林排擠，妙麗對你仍抱持懷疑。",
                "next_id": "CH8",
                "effect": effect_gain_hermione,
                "condition": "is_slytherin",
            },
        ],
    }

    # 第八章：禁忌森林 (The Forbidden Forest)
    nodes["CH8"] = {
        "id": "CH8",
        "text": (
            "【第八章：禁忌森林 (The Forbidden Forest)】\n"
            "你在禁忌森林中遇見一個黑影，正喝著獨角獸的血。"
        ),
        "choices": [
            {
                "text": "[選項 A] 僵在原地等待救援。",
                "result": "人馬費倫澤及時出現，將你救走並暗示黑魔王正在復甦。",
                "next_id": "CH9_1",
                "effect": None,
            },
            {
                "text": "[隱藏選項 B] (需爬說嘴) 仔細聆聽黑影的低語。",
                "result": "你聽懂蛇語，得知那是極度虛弱的佛地魔，獲得【黑魔王的弱點】情報。",
                "next_id": "CH9_1",
                "effect": effect_gain_dark_intel,
                "condition": "has_parseltongue",
            },
            {
                "text": "[選項 C] 攻擊或轉身逃跑。",
                "result": "你正面與黑影衝突，[BAD END - 死亡]。",
                "next_id": None,
                "effect": None,
            },
        ],
    }

    # 第九章 Part 1：巫師棋 (Wizard's Chess)
    nodes["CH9_1"] = {
        "id": "CH9_1",
        "text": (
            "【第九章 Part 1：巫師棋 (Wizard's Chess)】\n"
            "你來到巨大的巫師棋盤前，必須贏下這場棋局。"
        ),
        "choices": [
            {
                "text": "[情況 1：有榮恩] [選項 A] 同意榮恩犧牲。",
                "result": "榮恩倒下，你含淚繼續前進，棋局獲勝。",
                "next_id": "CH9_2",
                "effect": None,
                "condition": "has_ron",
            },
            {
                "text": "[情況 2：無榮恩] [選項 A] 自己下棋，犧牲棋子。",
                "result": "若【智力 = 高】你勉強獲勝；若普通則在激戰中敗北。",
                "next_id": "CH9_2",  # 之後可在 main 中根據智力判定是否 BAD END
                "effect": None,
                "condition": "no_ron",
            },
            {
                "text": "[情況 2：無榮恩] [選項 B] 嘗試作弊。",
                "result": "你破壞規則，[BAD END - 被殺]：棋子群起攻擊你。",
                "next_id": None,
                "effect": None,
                "condition": "no_ron",
            },
        ],
    }

    # 第九章 Part 2：火焰與魔藥 (The Potions Fire)
    nodes["CH9_2"] = {
        "id": "CH9_2",
        "text": (
            "【第九章 Part 2：火焰與魔藥 (The Potions Fire)】\n"
            "黑色火焰擋住去路，桌上擺著七瓶魔藥。"
        ),
        "choices": [
            {
                "text": "[情況 1：有妙麗] 妙麗冷靜推理，指出正確的瓶子。",
                "result": "在妙麗的幫助下，你順利穿過火焰。",
                "next_id": "CH10",
                "effect": None,
                "condition": "has_hermione",
            },
            {
                "text": "[情況 2：無妙麗] [選項 A] 隨便喝一瓶。",
                "result": "你賭上性命，[BAD END - 劇毒身亡]。",
                "next_id": None,
                "effect": None,
                "condition": "no_hermione",
            },
            {
                "text": "[情況 2：無妙麗] [隱藏選項 B] (需魔藥學加成) 分析氣味。",
                "result": "你回想起石內卜的教導，成功找出解藥。",
                "next_id": "CH10",
                "effect": None,
                "condition": "no_hermione_and_potion_bonus",
            },
        ],
    }

    # 第十章：最終決戰 (The Man with Two Faces)
    nodes["CH10"] = {
        "id": "CH10",
        "text": (
            "【第十章：最終決戰 (The Man with Two Faces)】\n"
            "你面對的是奎若與佛地魔的雙重威脅，命運即將定型。"
        ),
        "choices": [
            {
                "text": "[葛來分多路線] [選項 A] 『我永遠不會加入你！』(抵抗)",
                "result": "[TRUE END - 傳奇的開始] 母親的愛保護了你，葛來分多贏得學院盃。",
                "next_id": None,
                "effect": None,
                "condition": "is_gryffindor",
            },
            {
                "text": "[葛來分多路線] [選項 B] 交出石頭。",
                "result": "[BAD END - 黑暗降臨] 佛地魔重獲新生，世界陷入黑暗。",
                "next_id": None,
                "effect": None,
                "condition": "is_gryffindor",
            },
            {
                "text": "[史萊哲林路線] [選項 A] 『教導我黑魔法，我就把石頭給你。』(加入)",
                "result": "[VILLAIN END - 黑魔王的學徒] 你成為史上最強大的食死人。",
                "next_id": None,
                "effect": None,
                "condition": "is_slytherin",
            },
            {
                "text": "[史萊哲林路線] [選項 B] 『你太虛弱了，我不屬於任何人！』(背叛)",
                "result": "[RIVAL END - 新魔王誕生] 你摧毀奎若，帶著石頭成為第三勢力。",
                "next_id": None,
                "effect": None,
                "condition": "is_slytherin",
            },
            {
                "text": "[特殊情況] [隱藏選項 C] 用蛇語命令奎若：『停下！別碰他！』",
                "result": "[SECRET END - 狡猾的勝利] 你利用情報與蛇語干擾佛地魔，靠智慧取勝。",
                "next_id": None,
                "effect": None,
                "condition": "secret_end_available",
            },
        ],
    }

    start_id = "CH1"
    return nodes, start_id