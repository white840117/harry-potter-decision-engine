import turtle
import os

from main import get_story, create_initial_state, apply_choice, get_node

WIDTH, HEIGHT = 800, 600


# ------------ 初始化 Turtle 畫面與全域物件 ------------
wn = turtle.Screen()
wn.title("哈利波特：命運的抉擇 V3.2")
wn.bgcolor("#2b2b2b")
wn.setup(width=WIDTH, height=HEIGHT)
wn.tracer(0)

pen = turtle.Turtle()
pen.hideturtle()
pen.penup()

button_zones = []  # 儲存按鈕座標與對應的選項物件

# 是否目前在顯示 result 畫面
is_showing_result = False
# 在 result 畫面點擊後要前往的下一個節點（或 None 表示結局畫面）
pending_next_node = None
pending_is_end = False


# 從 main / story_data 取得故事與狀態
nodes, start_id = get_story()
state = create_initial_state()
current_node = get_node(nodes, start_id)


def set_background(image_file):
    """ 設定或清除背景圖片（目前可選，若無對應檔案則忽略） """
    if image_file and os.path.exists(image_file):
        try:
            wn.addshape(image_file)
            wn.bgpic(image_file)
        except turtle.TurtleGraphicsError:
            print(f"Error: 無法載入圖片 {image_file}，請確保是 GIF 或 PNG 格式。")
            wn.bgcolor("#2b2b2b")
    else:
        wn.bgcolor("#2b2b2b")


def draw_text(text, x, y, size=14, color="white", align="left", bg_color=None):
    """ 繪製文字，可選背景色以提高可讀性 """
    if bg_color:
        pen.goto(x - 10, y + 20)
        pen.color(bg_color)
        pen.begin_fill()
        for _ in range(2):
            pen.forward(620)
            pen.right(90)
            pen.forward(100)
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


def draw_button(x, y, w, h, text, choice_obj):
    pen.goto(x, y)
    pen.color("#4a4a4a")
    pen.begin_fill()
    for _ in range(2):
        pen.forward(w)
        pen.right(90)
        pen.forward(h)
        pen.right(90)
    pen.end_fill()

    pen.goto(x + 15, y - 35)
    pen.color("#00ffcc")
    pen.write(text, align="left", font=("Arial", 12, "normal"))

    button_zones.append((x, y, x + w, y - h, choice_obj))


def update_screen():
    pen.clear()
    button_zones.clear()

    # 1. 狀態列
    status = f"學院: {state.get('house')} | 智力: {state.get('intelligence')} | Ron: {state.get('has_ron')} | Hermione: {state.get('has_hermione')}"
    draw_text(status, -300, 260, size=10, color="yellow", bg_color="#2b2b2b")

    # 2. 劇情文字
    draw_text(current_node["text"], -280, 210, size=15, color="white", bg_color="#2b2b2b")

    # 3. 選項按鈕（目前不做條件過濾，直接顯示所有 choices）
    choices = current_node.get("choices", [])
    start_y = -40
    for i, choice in enumerate(choices):
        draw_button(-300, start_y - (i * 80), 600, 60, choice["text"], choice)

    wn.update()


def on_click(x, y):
    global current_node, is_showing_result, pending_next_node, pending_is_end

    # 如果當前在 result 畫面，任何點擊都進入下一步
    if is_showing_result:
        is_showing_result = False
        pen.clear()
        button_zones.clear()

        if pending_is_end:
            # 結局：顯示最終狀態並結束
            draw_text("=== Game Over ===", -120, 50, size=20, color="red", bg_color="#ffffff")
            draw_text(str(state), -300, -20, size=10, color="yellow", bg_color="#f9f9f9")
            wn.update()
            return

        # 還有下一章節，切換 current_node 並重新畫畫面
        if pending_next_node is not None:
            current_node = pending_next_node
        update_screen()
        return

    # 一般章節畫面：判斷點到哪個選項
    for btn in button_zones:
        bx1, by1, bx2, by2, choice = btn
        if bx1 <= x <= bx2 and by2 <= y <= by1:
            next_node = apply_choice(choice, state, nodes, current_node_id=current_node["id"])

            # 切換到 result 模式
            is_showing_result = True
            pending_next_node = next_node
            pending_is_end = next_node is None

            pen.clear()
            button_zones.clear()

            # 顯示這個選項的 result（如果有），否則提示點擊繼續
            if "result" in choice and choice["result"]:
                draw_text(choice["result"], -280, 100, size=15, color="white", bg_color="#2b2b2b")
            else:
                draw_text("(沒有額外結果敘述) 點擊畫面繼續...", -250, 0, size=14, color="white", bg_color="#2b2b2b")

            # 提示
            draw_text("(點擊任意位置繼續)", -200, -150, size=12, color="yellow", bg_color="#2b2b2b")
            wn.update()
            return


def run_gui():
    wn.onscreenclick(on_click)
    update_screen()
    turtle.mainloop()


if __name__ == "__main__":
    run_gui()