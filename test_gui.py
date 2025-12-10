import turtle

from main import get_story, create_initial_state, get_node, apply_choice

# ==========================================
# 1. 從 main / story_data 導入劇情與狀態 (Data & State)
# ==========================================

nodes, start_id = get_story()
state = create_initial_state()
current_node = get_node(nodes, start_id)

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
    """ 根據 current_node 和 state 更新畫面 """
    pen.clear()
    button_zones.clear()

    # 1. 顯示狀態列 (Y: 350 -> 260)
    skills = []
    if state.get("has_parseltongue"):
        skills.append("爬說嘴")
    if state.get("magic_awakened"):
        skills.append("魔力覺醒")
    status_str = f"學院: {state.get('house') or '未定'} | 技能: {', '.join(skills) or '無'}"
    draw_text(status_str, -300, 260, size=10, color="yellow")

    # 2. 顯示劇情文字 (Y: 280 -> 210)
    draw_text(current_node["text"], -280, 210, size=15)

    # 3. 顯示按鈕 (Y: -50 -> -40)
    # 按鈕寬度從 800 -> 600
    start_y = -40
    for i, choice in enumerate(current_node["choices"]):
        draw_button(-300, start_y - (i * 80), 600, 60, choice["text"], i)

    wn.update()


# ==========================================
def on_click(x, y):
    global current_node

    for btn in button_zones:
        bx1, by1, bx2, by2, idx = btn
        if bx1 <= x <= bx2 and by2 <= y <= by1:
            choice = current_node["choices"][idx]

            # 使用 main 裡的 apply_choice 更新狀態並獲得下一節點
            next_node = apply_choice(choice, state, nodes)

            # 若有結果描述，可以在終端印出（之後可改成畫在畫面上）
            if "result" in choice and choice["result"]:
                print("結果:\n" + choice["result"])

            if next_node is None:
                # 遊戲結束，顯示簡單結束畫面
                pen.clear()
                button_zones.clear()
                draw_text("=== 遊戲結束 ===", -100, 50, size=20, color="red")
                draw_text(str(state), -300, 0, size=10, color="yellow")
                wn.update()
            else:
                current_node = next_node
                update_screen()
            return


def run_gui():
    wn.onscreenclick(on_click)
    update_screen()
    turtle.mainloop()


if __name__ == "__main__":
    run_gui()