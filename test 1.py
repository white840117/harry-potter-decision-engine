import turtle
import time
import os

# ==========================================
# 1. 遊戲狀態與設定 (Game State)
# ==========================================

# 玩家初始狀態
player = {
    "chapter": "ch1",
    "house": None,  # Gryffindor, Slytherin, Ravenclaw
    "stats": {
        "intelligence": "Normal",  # Normal, High
    },
    "skills": [],  # 爬說嘴, 魔藥加成
    "friends": [],  # Ron, Hermione, Malfoy
    "intel": False  # 是否獲得黑魔王情報
}

# 視窗設定
WIDTH, HEIGHT = 1200, 675

# ==========================================
# 2. 劇本數據庫 (Script Data - V3.2 + 圖片)
# ==========================================

script_data = {
    # --- 第一章 ---
    "ch1": {
        "text": "【第一章：爬蟲館的意外】\n達力把你推開，趴在玻璃上。蟒蛇正看著你。",
        # 在這裡指定背景圖片檔案名稱
        "bg_image": "CH1.gif",
        "options": [
            {"text": "A. 憤怒地盯著玻璃 (魔力覺醒)", "next": "ch2", "effect": "magic_awake"},
            {"text": "B. 忍氣吞聲", "next": "bad_end_1", "effect": None},
            {"text": "C. 用嘶嘶聲說話", "next": "ch2", "effect": "get_parseltongue"}
        ]
    },
    "bad_end_1": {"text": "【BAD END】你壓抑了天賦，一生都在儲藏室度過。", "options": []},

    # --- 第二章 ---
    "ch2": {
        "text": "【第二章：海格與信】\n海格撞門而入，告訴你是一個巫師。",
        # 第二章沒有圖片，設為 None
        "bg_image": None,
        "options": [
            {"text": "A. 吃蛋糕，詢問身世", "next": "ch3", "effect": None},
            {"text": "B. 拒絕相信魔法", "next": "bad_end_2", "effect": None}
        ]
    },
    "bad_end_2": {"text": "【BAD END】錯失良機，海格失望地離開了。", "options": []},

    # --- 第三章 ---
    "ch3": {
        "text": "【第三章：火車上的社交】\n榮恩與馬份先後出現。",
        "options": [
            {"text": "A. 請榮恩吃零食", "next": "ch4", "effect": None},
            {"text": "B. 接受馬份的握手", "next": "ch4", "effect": None},
            {"text": "C. 獨自看書", "next": "ch4", "effect": None}
        ]
    },

    # --- 第四章 (屬性鎖定) ---
    "ch4": {
        "text": "【第四章：分類帽的決斷】\n分類帽在你頭上低語...",
        "options": [
            {"text": "A. 不要史萊哲林 (葛來分多)", "next": "ch5", "effect": "set_gryffindor"},
            {"text": "B. 我要變得強大 (史萊哲林)", "next": "ch5", "effect": "set_slytherin"},
            {"text": "C. 我想追求智慧 (雷文克勞)", "next": "ch5", "effect": "set_ravenclaw"}
        ]
    },

    # --- 第五章 ---
    "ch5": {
        "text": "【第五章：魔藥學的刁難】\n石內卜教授正在點名羞辱你。",
        "options": [
            {"text": "A. 老實回答不知道", "next": "ch6", "effect": None},
            {"text": "B. 頂嘴", "next": "ch6", "effect": None},
            # 條件選項：限史萊哲林
            {"text": "C. 私下找石內卜 (限史萊哲林)", "next": "ch6", "effect": "get_potion_bonus", "condition": "is_slytherin"}
        ]
    },

    # --- 第六章 ---
    "ch6": {
        "text": "【第六章：午夜決鬥】\n為了躲避飛七，你們誤入三樓禁區走廊。",
        "options": [
            {"text": "A. 使用「阿羅哈美拉」開鎖", "next": "ch7", "effect": None},
            {"text": "B. 投降或逃跑失敗", "next": "bad_end_3", "effect": None}
        ]
    },
    "bad_end_3": {"text": "【BAD END】你被學校開除了。", "options": []},

    # --- 第七章 (邏輯分支點) ---
    "ch7": {
        "text": "【第七章：萬聖節巨怪】\n巨怪闖入，妙麗還在女廁裡！",
        "options": [
            # 葛來分多/雷文克勞 選項
            {"text": "A. 衝去救人 (獲得隊友)", "next": "ch8", "effect": "get_trio", "condition": "not_slytherin"},
            {"text": "B. 逃跑找老師 (失去隊友)", "next": "bad_end_4", "effect": None, "condition": "not_slytherin"},
            # 史萊哲林 選項
            {"text": "A. 聽馬份的話跟蹤石內卜", "next": "ch8", "effect": "solo_mode", "condition": "is_slytherin"},
            {"text": "B. 違反馬份建議去救人", "next": "ch8", "effect": "solo_mode", "condition": "is_slytherin"}
        ]
    },
    "bad_end_4": {"text": "【BAD END】妙麗重傷退學，友誼破裂，遊戲結束。", "options": []},

    # --- 第八章 ---
    "ch8": {
        "text": "【第八章：禁忌森林】\n看見黑影在喝獨角獸的血。",
        "options": [
            {"text": "A. 僵在原地等待救援", "next": "logic_check_ch9_1", "effect": None},
            # 條件選項：需爬說嘴
            {"text": "B. 聆聽低語 (需爬說嘴)", "next": "logic_check_ch9_1", "effect": "get_intel",
             "condition": "has_parseltongue"},
            {"text": "C. 攻擊或逃跑", "next": "bad_end_5", "effect": None}
        ]
    },
    "bad_end_5": {"text": "【BAD END】你被黑影殺死了。", "options": []},

    # --- 第九章 Pt1 (棋局) ---
    # 這裡由 logic_check_ch9_1 決定跳轉到 ch9_part1_ron 或 ch9_part1_solo
    "ch9_part1_ron": {
        "text": "【第九章 Pt1：巫師棋】\n你有榮恩在身邊。",
        "options": [
            {"text": "A. 同意榮恩犧牲", "next": "logic_check_ch9_2", "effect": None}
        ]
    },
    "ch9_part1_solo": {
        "text": "【第九章 Pt1：巫師棋】\n你必須自己下這盤棋。",
        "options": [
            {"text": "A. 依靠智力冷酷計算", "next": "logic_check_ch9_solo_result", "effect": None},
            {"text": "B. 試圖作弊", "next": "bad_end_6", "effect": None}
        ]
    },
    "bad_end_6": {"text": "【BAD END】棋局敗北，你被白皇后刺穿。", "options": []},

    # --- 第九章 Pt2 (魔藥) ---
    # 這裡由 logic_check_ch9_2 決定跳轉
    "ch9_part2_hermione": {
        "text": "【第九章 Pt2：火焰與魔藥】\n妙麗瞬間解開了謎題。",
        "options": [
            {"text": "A. 前往最後一關", "next": "logic_check_ch10", "effect": None}
        ]
    },
    "ch9_part2_solo": {
        "text": "【第九章 Pt2：火焰與魔藥】\n沒有妙麗，只能靠自己。",
        "options": [
            {"text": "A. 隨便喝一瓶", "next": "bad_end_7", "effect": None},
            # 條件選項：需魔藥加成
            {"text": "B. 分析氣味 (需魔藥加成)", "next": "logic_check_ch10", "effect": None, "condition": "has_potion_bonus"}
        ]
    },
    "bad_end_7": {"text": "【BAD END】那是劇毒的蕁麻酒。你倒下了。", "options": []},

    # --- 第十章 (結局分支) ---
    # 葛來分多路線
    "ch10_gryffindor": {
        "text": "【最終決戰】佛地魔逼你交出魔法石。",
        "options": [
            {"text": "A. 我永遠不會加入你！(抵抗)", "next": "true_end", "effect": None},
            {"text": "B. 交出石頭", "next": "bad_end_8", "effect": None},
            {"text": "C. 用蛇語命令奎若 (隱藏)", "next": "secret_end", "effect": None, "condition": "can_trigger_secret"}
        ]
    },
    # 史萊哲林路線
    "ch10_slytherin": {
        "text": "【最終決戰】佛地魔：「世上沒有善惡，只有力量。」",
        "options": [
            {"text": "A. 教導我 (加入)", "next": "villain_end", "effect": None},
            {"text": "B. 我不屬於任何人 (背叛)", "next": "rival_end", "effect": None},
            {"text": "C. 用蛇語命令奎若 (隱藏)", "next": "secret_end", "effect": None, "condition": "can_trigger_secret"}
        ]
    },

    # --- 結局 ---
    "true_end": {"text": "【TRUE END】傳奇的開始\n母親的愛保護了你，葛來分多贏得學院盃。", "options": []},
    "bad_end_8": {"text": "【BAD END】黑暗降臨\n佛地魔復活了，世界陷入黑暗。", "options": []},
    "villain_end": {"text": "【VILLAIN END】黑魔王的學徒\n你成為了史上最強大的食死人。", "options": []},
    "rival_end": {"text": "【RIVAL END】新魔王誕生\n你摧毀了奎若，帶著石頭成為第三勢力。", "options": []},
    "secret_end": {"text": "【SECRET END】狡猾的勝利\n你利用情報與蛇語智取了黑魔王。", "options": []},
}

# ==========================================
# 3. 邏輯判定函數 (Logic Handlers)
# ==========================================

# (請在此處貼上完整的 apply_effect, check_condition_met, handle_logic_jump 函數)
# ...

def apply_effect(effect):
    """ 處理屬性、技能與狀態更新 """
    if not effect: return
    # print(f"DEBUG: Effect triggered -> {effect}")
    if effect == "get_parseltongue":
        if "爬說嘴" not in player["skills"]:
            player["skills"].append("爬說嘴")
    elif effect == "set_gryffindor":
        player["house"] = "Gryffindor"
        player["stats"]["intelligence"] = "Normal"
        player["friends"] = ["Ron", "Hermione"]
    elif effect == "set_slytherin":
        player["house"] = "Slytherin"
        player["stats"]["intelligence"] = "High"
        player["friends"] = ["Malfoy"]
    elif effect == "set_ravenclaw":
        player["house"] = "Ravenclaw"
        player["stats"]["intelligence"] = "High"
        player["friends"] = []
    elif effect == "get_potion_bonus":
        player["skills"].append("魔藥加成")
    elif effect == "get_trio":
        if "Ron" not in player["friends"]: player["friends"].append("Ron")
        if "Hermione" not in player["friends"]: player["friends"].append("Hermione")
    elif effect == "solo_mode":
        player["friends"] = []
    elif effect == "get_intel":
        player["intel"] = True


def check_condition_met(condition):
    """ 檢查選項是否應該顯示 """
    if not condition: return True
    if condition == "is_slytherin":
        return player["house"] == "Slytherin"
    if condition == "not_slytherin":
        return player["house"] != "Slytherin"
    if condition == "has_parseltongue":
        return "爬說嘴" in player["skills"]
    if condition == "has_potion_bonus":
        return "魔藥加成" in player["skills"]
    if condition == "can_trigger_secret":
        return "爬說嘴" in player["skills"] and player["intel"] == True
    return True


def handle_logic_jump(next_step):
    """ 處理複雜的章節跳轉邏輯 """
    if next_step == "logic_check_ch9_1":
        if "Ron" in player["friends"]:
            return "ch9_part1_ron"
        else:
            return "ch9_part1_solo"
    if next_step == "logic_check_ch9_solo_result":
        if player["stats"]["intelligence"] == "High":
            return "logic_check_ch9_2"
        else:
            return "bad_end_6"
    if next_step == "logic_check_ch9_2":
        if "Hermione" in player["friends"]:
            return "ch9_part2_hermione"
        else:
            return "ch9_part2_solo"
    if next_step == "logic_check_ch10":
        if player["house"] == "Slytherin":
            return "ch10_slytherin"
        else:
            return "ch10_gryffindor"
    return next_step


# ==========================================
# 4. GUI 繪圖與事件 (Turtle Setup)
# ==========================================

wn = turtle.Screen()
wn.title("哈利波特：命運的抉擇 V3.2")
wn.bgcolor("#2b2b2b")
wn.setup(width=WIDTH, height=HEIGHT)
wn.tracer(0)

pen = turtle.Turtle()
pen.hideturtle()
pen.penup()

button_zones = []  # 儲存按鈕座標與對應的選項物件


def set_background(image_file):
    """ 設定或清除背景圖片 """
    if image_file and os.path.exists(image_file):
        try:
            # 註冊圖片形狀 (雖然是用作背景，但這有時能解決格式問題)
            wn.addshape(image_file)
            wn.bgpic(image_file)
        except turtle.TurtleGraphicsError:
            print(f"Error: 無法載入圖片 {image_file}，請確保是 GIF 或 PNG 格式。")
            wn.bgpic("nopic")  # 清除背景
    else:
        wn.bgpic("nopic")  # 清除背景，恢復純色


def draw_text(text, x, y, size=14, color="white", align="left", bg_color=None):
    """ 繪製文字，可選背景色以提高可讀性 """
    if bg_color:
        # 繪製文字背景框
        pen.goto(x - 10, y + 20)
        pen.color(bg_color)
        pen.begin_fill()
        for _ in range(2):
            pen.forward(620)  # 假設文字框寬度
            pen.right(90)
            pen.forward(100)  # 假設文字框高度
            pen.right(90)
        pen.end_fill()

    pen.goto(x, y)
    pen.color(color)
    limit = 35
    lines = text.split('\n')
    final_lines = []
    for line in lines:
        for i in range(0, len(line), limit):
            final_lines.append(line[i:i + limit])

    for line in final_lines:
        pen.write(line, align=align, font=("Arial", size, "bold"))
        pen.sety(pen.ycor() - 25)


def draw_button(x, y, w, h, text, option_obj):
    pen.goto(x, y)
    pen.color("#4a4a4a")
    pen.begin_fill()
    for _ in range(2):
        pen.forward(w)
        pen.right(90)
        pen.forward(h)
        pen.right(90)
    pen.end_fill()

    # 按鈕文字
    pen.goto(x + 15, y - 35)
    pen.color("#00ffcc")
    pen.write(text, align="left", font=("Arial", 12, "normal"))

    # 儲存點擊範圍
    button_zones.append((x, y, x + w, y - h, option_obj))


def update_screen():
    pen.clear()
    button_zones.clear()

    current_scene = script_data.get(player["chapter"])
    if not current_scene:
        draw_text(f"Error: Missing Data for {player['chapter']}", -300, 100)
        wn.update()
        return

    # 1. 設定背景圖片
    bg_image = current_scene.get("bg_image")
    set_background(bg_image)

    # 決定文字顏色和背景 (有圖片時加深背景以防看不清)
    text_color = "white"
    text_bg = "#2b2b2b" if bg_image else None

    # 2. 狀態列
    status = f"章節: {player['chapter']} | 學院: {player['house']} | 技能: {player['skills']}"
    # 如果有背景圖，把狀態列移到更上方或加背景框
    draw_text(status, -300, 280, size=10, color="yellow", bg_color=text_bg if bg_image else None)

    # 3. 劇情文字
    # 如果有背景圖，文字位置稍微下移，並加上半透明背景框
    text_y = 230 if bg_image else 210
    draw_text(current_scene["text"], -280, text_y, size=15, color=text_color, bg_color=text_bg)

    # 4. 選項按鈕
    visible_options = []
    for opt in current_scene["options"]:
        if check_condition_met(opt.get("condition")):
            visible_options.append(opt)

    start_y = -40
    for i, option in enumerate(visible_options):
        draw_button(-300, start_y - (i * 80), 600, 60, option["text"], option)

    wn.update()


def on_click(x, y):
    for btn in button_zones:
        bx1, by1, bx2, by2, opt = btn
        if bx1 <= x <= bx2 and by2 <= y <= by1:
            # 1. 執行效果
            apply_effect(opt["effect"])
            # 2. 邏輯跳轉
            next_step = handle_logic_jump(opt["next"])
            # 3. 更新章節
            player["chapter"] = next_step
            # 4. 重繪畫面 (會觸發背景更新)
            update_screen()
            return


wn.onscreenclick(on_click)
update_screen()
turtle.mainloop()