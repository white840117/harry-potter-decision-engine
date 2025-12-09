import turtle
import time

# ==========================================
# 1. 遊戲狀態與劇本數據 (Data & State)
# ==========================================

# 玩家狀態
player = {
    "chapter": "ch1",
    "house": None,
    "stats": {"courage": "Normal", "intelligence": "Normal", "luck": "Normal"},
    "skills": [],
    "friends": [],
    "intel": False
}

# 劇本數據 (V3.2 範例)
script_data = {
    "ch1": {
        "text": "【第一章：爬蟲館的意外】\n達力把你推開，趴在玻璃上。蟒蛇正看著你。",
        "options": [
            {"text": "A. 憤怒地盯著玻璃", "next": "ch2", "effect": "magic_awake"},
            {"text": "B. 忍氣吞聲", "next": "bad_end_1", "effect": None},
            {"text": "C. 用嘶嘶聲說話", "next": "ch2", "effect": "get_parseltongue"}
        ]
    },
    "ch2": {
        "text": "【第二章：海格與信】\n海格撞門而入，遞給你一塊壓扁的蛋糕。",
        "options": [
            {"text": "A. 吃蛋糕，詢問身世", "next": "ch3", "effect": None},
            {"text": "B. 拒絕相信魔法", "next": "bad_end_2", "effect": None}
        ]
    },
    "bad_end_1": {
        "text": "【BAD END】你壓抑了天賦，一生都在儲藏室度過。",
        "options": []
    },
    "bad_end_2": {
        "text": "【BAD END】錯失良機，你沒有去霍格華茲。",
        "options": []
    },
    "ch3": {
        "text": "【第三章】(請依照 V3.2 劇本擴充...)",
        "options": []
    }
}

# ==========================================
# 2. Turtle 初始化與繪圖函數 (GUI Setup)
# ==========================================

wn = turtle.Screen()
wn.title("哈利波特：命運的抉擇 V3.2")
wn.bgcolor("#2b2b2b")

# ----------------------------------------------------
# [修改] 解析度調整為 1200 x 675 (原本的 75%)
# ----------------------------------------------------
wn.setup(width=1200, height=675)
# ----------------------------------------------------

wn.tracer(0)
pen = turtle.Turtle()
pen.hideturtle()
pen.penup()

button_zones = []


def draw_text(text, x, y, size=14, color="white", align="left"):
    """ 繪製文字 (字體隨視窗縮小調整) """
    pen.goto(x, y)
    pen.color(color)

    # 換行邏輯 (視窗變窄，每行字數減少到約 35 字)
    limit = 35
    lines = text.split('\n')
    final_lines = []
    for line in lines:
        for i in range(0, len(line), limit):
            final_lines.append(line[i:i + limit])

    for line in final_lines:
        pen.write(line, align=align, font=("Arial", size, "normal"))
        pen.sety(pen.ycor() - 25)  # 行距縮小


def draw_button(x, y, w, h, text, index):
    """ 繪製選項按鈕 """
    pen.goto(x, y)
    pen.color("#4a4a4a")
    pen.begin_fill()
    for _ in range(2):
        pen.forward(w)
        pen.right(90)
        pen.forward(h)
        pen.right(90)
    pen.end_fill()

    # 按鈕文字位置微調
    draw_text(text, x + 15, y - 35, size=12, color="#00ffcc")

    button_zones.append((x, y, x + w, y - h, index))


def update_screen():
    """ 更新畫面 (所有座標依照 0.75 比例縮放) """
    pen.clear()
    button_zones.clear()

    current_scene = script_data.get(player["chapter"], None)
    if not current_scene:
        draw_text("Error: 找不到章節數據", -300, 150)
        wn.update()
        return

    # 1. 顯示狀態列 (Y: 350 -> 260)
    status_str = f"學院: {player['house'] or '未定'} | 技能: {', '.join(player['skills'])}"
    draw_text(status_str, -300, 260, size=10, color="yellow")

    # 2. 顯示劇情文字 (Y: 280 -> 210)
    draw_text(current_scene["text"], -280, 210, size=15)

    # 3. 顯示按鈕 (Y: -50 -> -40)
    # 按鈕寬度從 800 -> 600
    start_y = -40
    for i, option in enumerate(current_scene["options"]):
        draw_button(-300, start_y - (i * 80), 600, 60, option["text"], i)

    wn.update()


# ==========================================
# 3. 邏輯處理 (Logic)
# ==========================================

def apply_effect(effect):
    if effect == "get_parseltongue":
        if "爬說嘴" not in player["skills"]:
            player["skills"].append("爬說嘴")
            print("系統：獲得技能【爬說嘴】")
    elif effect == "magic_awake":
        pass


def check_logic_jump(next_chapter):
    # V3.2 邏輯範例
    if next_chapter == "ch9_check":
        if player["stats"]["intelligence"] == "High":
            return "ch9_part2"
        else:
            return "bad_end_chess"
    return next_chapter


def on_click(x, y):
    current_scene = script_data.get(player["chapter"])
    if not current_scene: return

    for btn in button_zones:
        bx1, by1, bx2, by2, idx = btn
        if bx1 <= x <= bx2 and by2 <= y <= by1:
            selected_option = current_scene["options"][idx]
            apply_effect(selected_option["effect"])
            next_step = check_logic_jump(selected_option["next"])
            player["chapter"] = next_step
            update_screen()
            return


wn.onscreenclick(on_click)
update_screen()
turtle.mainloop()