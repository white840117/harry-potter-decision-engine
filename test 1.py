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

    # ... (以下省略 CH3 到 CH10 的內容，請使用之前的完整版數據) ...
    # 為了縮短篇幅，這裡只列出前兩章作為示範。
    # 請將完整的 script_data 複製到這裡。
}


# (請在此處貼上完整的 script_data)
# ...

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