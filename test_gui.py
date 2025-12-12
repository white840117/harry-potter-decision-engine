import turtle
import os

from main import get_story, create_initial_state, apply_choice, get_node

WIDTH, HEIGHT = 1200, 675


# ------------ 初始化 Turtle 畫面與全域物件 ------------
wn = turtle.Screen()
wn.title("Harry Potter: The Choice of Destiny")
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

# 章節歷史：用來實現「回到上一章」功能
# 每次做出選擇前，把 (當前節點ID, state快照) 推入這個列表
history = []


def build_status_text():
    """
    - 顯示目前章節 ID
    - 學院（house）
    - 智力（intelligence）
    - 技能：爬說嘴 / 魔藥加成
    - 朋友：Ron / Hermione
    - 情報：是否掌握黑魔王情報
    """

    chapter = current_node.get("id", "?")

    house = state.get("house") or "Not assigned"
    intelligence = state.get("intelligence") or "Normal"

    skills = []
    if state.get("has_parseltongue"):
        skills.append("Parseltongue")
    if state.get("has_potion_bonus"):
        skills.append("Potion Bonus")
    skills_text = ",".join(skills) if skills else "None"

    friends = []
    if state.get("has_ron"):
        friends.append("Ron")
    if state.get("has_hermione"):
        friends.append("Hermione")
    if state.get("has_malfoy"):
        friends.append("Malfoy")
    friends_text = ",".join(friends) if friends else "None"

    intel_text = "Dark Secrets" if state.get("has_dark_intel") else "None"

    return (
        f"Chapter: {chapter} | House: {house} | Intelligence: {intelligence} | Skill: {skills_text} | Friend: {friends_text} | Info: {intel_text}"
    )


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
    """繪製文字。bg_color 參數目前不在此處畫背景，由上層控制。"""

    pen.goto(x, y)
    pen.color(color)
    limit = 200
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
    pen.color("#1E1E1E")
    pen.begin_fill()
    for _ in range(2):
        pen.forward(w)
        pen.right(90)
        # 將按鈕高度略微減少，讓背景露出更多
        pen.forward(h - 10)
        pen.right(90)
    pen.end_fill()

    # 調整文字位置以適配較矮的按鈕，並改用白色文字
    text_y = y - 30
    text_x = x + 15
    # 如果是 Back 按鈕，只移動文字位置（矩形不變）
    if isinstance(choice_obj, dict) and choice_obj.get("__type") == "back":
        # 在目前基準上，文字往下 20、往右 40
        text_y = y - 22
        text_x = x + 36

    pen.goto(text_x, text_y)
    pen.color("white")
    pen.write(text, align="left", font=("Arial", 12, "bold"))

    button_zones.append((x, y, x + w, y - h, choice_obj))


def is_choice_visible(choice):
    cond = choice.get("condition")
    if not cond:
        return True

    house = state.get("house")
    has_parseltongue = state.get("has_parseltongue")
    has_ron = state.get("has_ron")
    has_hermione = state.get("has_hermione")
    has_potion_bonus = state.get("has_potion_bonus")
    has_dark_intel = state.get("has_dark_intel")

    handlers = {
        "is_slytherin": lambda: house == "Slytherin",
        "is_gryffindor_or_ravenclaw": lambda: house in ("Gryffindor", "Ravenclaw"),
        "is_gryffindor": lambda: house == "Gryffindor",
        "is_ravenclaw": lambda: house == "Ravenclaw",
        "has_parseltongue": lambda: has_parseltongue is True,
        "has_ron": lambda: has_ron is True,
        "no_ron": lambda: not has_ron,
        "has_hermione": lambda: has_hermione is True,
        "no_hermione": lambda: not has_hermione,
        "no_hermione_and_potion_bonus": lambda: (not has_hermione) and has_potion_bonus is True,
        "secret_end_available": lambda: has_parseltongue and has_dark_intel,
    }

    check = handlers.get(cond)
    if check is None:
        # 未知條件，預設為可見，避免卡死
        return True
    return check()

def get_background_for_node(node):
    """根據章節或選項決定背景圖檔名。"""
    node_id = node.get("id")

    # 章節背景
    chapter_bg_map = {
        "CH1": "Gif/CH1.gif",
        "CH2": "Gif/CH2.gif",
        "CH3": "Gif/CH3.gif",
        "CH4": "Gif/CH4.gif",
        "CH5": "Gif/CH5.gif",
        "CH6": "Gif/CH6.gif",
        "CH7": "Gif/CH7.gif",
        "CH8": "Gif/CH8.gif",
        "CH9_1": "Gif/CH9-PART1.gif",
        "CH9_2": "Gif/CH9-PART2.gif",
        "CH10": "Gif/CH10.gif",
    }

    return chapter_bg_map.get(node_id)

def get_result_bg(node_id: str, choice_index: int) -> str | None:
    """依章節 + 選項索引回傳對應的 result 背景。

    注意：choice_index 必須對應 story_data.py 裡該章節 choices 的原始順序
    （包含被條件隱藏的選項）。如果某個組合沒有在 map 裡，就回傳 None，
    這樣就會沿用章節背景。
    """

    result_bg_map = {
        # CH1 三個選項 A/B/C
        ("CH1", 0): "Gif/CH1-A.gif",
        ("CH1", 1): "Gif/CH1-B.gif",
        ("CH1", 2): "Gif/CH1-C.gif",

        # CH2 兩個選項 A/B
        ("CH2", 0): "Gif/CH2-A.gif",
        ("CH2", 1): "Gif/CH2-B.gif",

        # CH3 三個選項 A/B/C
        ("CH3", 0): "Gif/CH3-A.gif",
        ("CH3", 1): "Gif/CH3-B.gif",
        ("CH3", 2): "Gif/CH3-C.gif",

        # CH4 三個選項 A/B/C
        ("CH4", 0): "Gif/CH4-A.gif",
        ("CH4", 1): "Gif/CH4-B.gif",
        ("CH4", 2): "Gif/CH4-C.gif",

        # CH5 三個選項 A/B/C（C 只有 Slytherin 看得到）
        ("CH5", 0): "Gif/CH5-A.gif",
        ("CH5", 1): "Gif/CH5-B.gif",
        ("CH5", 2): "Gif/CH5-C.gif",

        # CH6 三個選項 A/B/C
        ("CH6", 0): "Gif/CH6-A.gif",
        ("CH6", 1): "Gif/CH6-B.gif",

        # CH7 四個選項 A/B/C/D（依不同學院顯示）
        ("CH7", 0): "Gif/CH7-1A.gif",
        ("CH7", 1): "Gif/CH7-1B.gif",
        ("CH7", 2): "Gif/CH7-2A.gif",
        ("CH7", 3): "Gif/CH7-2B.gif",

        # CH8 兩個選項 A/B（B 需要爬說嘴）
        ("CH8", 0): "Gif/CH8-A.gif",
        ("CH8", 1): "Gif/CH8-B.gif",

        # CH9_1 兩個選項 A/B（有 Ron / 沒 Ron →智力高, 智力低, 作弊）
        ("CH9_1", 0): "Gif/CH9-PART1-S1-A.gif",
        ("CH9_1", 1): "Gif/CH9-PART1-S2-A1.gif",
        ("CH9_1", 2): "Gif/CH9-PART1-S2-A2.gif",
        ("CH9_1", 3): "Gif/CH9-PART1-S2-B.gif",

        # CH9_2 三個選項 A/B/C（有 Hermione / 沒 Hermione / 沒 H 但有藥水）
        ("CH9_2", 0): "Gif/CH9-PART2-S1.gif",
        ("CH9_2", 1): "Gif/CH9-PART2-S2-A.gif",
        ("CH9_2", 2): "Gif/CH9-PART2-S2-B.gif",

        # CH10 5個結局 A/B/C/D/E
        ("CH10", 0): "Gif/CH10-S1-A.gif",
        ("CH10", 1): "Gif/CH10-S1-B.gif",
        ("CH10", 2): "Gif/CH10-S2-A.gif",
        ("CH10", 3): "Gif/CH10-S2-B.gif",
        ("CH10", 4): "Gif/CH10-SPECIAL.gif",
    }
    return result_bg_map.get((node_id, choice_index))

def update_screen():
    pen.clear()
    button_zones.clear()

    # 1. 背景圖片
    bg_image = get_background_for_node(current_node)
    set_background(bg_image)

    # 2. 上方背景條（由這裡統一繪製，避免多次覆蓋文字）
    top_bar_height = 100
    pen.goto(-WIDTH / 2, HEIGHT / 2)
    pen.color("#111111")
    pen.begin_fill()
    for _ in range(2):
        pen.forward(WIDTH)
        pen.right(90)
        pen.forward(top_bar_height)
        pen.right(90)
    pen.end_fill()

    # 3. 統一左邊界座標，讓狀態列、劇情靠左上角顯示
    left_x = -WIDTH / 2 + 20

    # 狀態列（左上角，略微貼近頂端，再向上 10）
    status = build_status_text()
    draw_text(status, left_x, HEIGHT / 2 - 20, size=10, color="burlywood1")

    # 劇情文字（緊接在狀態列下方，同樣再向上 10）
    draw_text(current_node["text"], left_x, HEIGHT / 2 - 50, size=15, color="white")

    # 3. 選項按鈕（目前不做條件過濾，直接顯示所有 choices）
    choices = [c for c in current_node.get("choices", []) if is_choice_visible(c)]
    # 調整選項區塊的起始位置與間距，讓選項之間的距離縮小 20
    start_y = -140
    step_y = 60  # 原本 80，現在縮小 20
    for i, choice in enumerate(choices):
        draw_button(-300, start_y - (i * step_y), 600, 60, choice["text"], choice)

    # 4. 若有上一章可回，畫一個 Back 按鈕在畫面最右上角
    if history:
        btn_w, btn_h = 100, 40
        margin = 10
        back_x = WIDTH / 2 - btn_w - margin
        back_y = HEIGHT / 2 - margin + 10
        draw_button(back_x, back_y, btn_w, btn_h, "Back", {"__type": "back"})

    wn.update()


def on_click(x, y):
    global current_node, is_showing_result, pending_next_node, pending_is_end, state, history

    # 如果當前在 result 畫面，任何點擊都進入下一步
    if is_showing_result:
        is_showing_result = False
        pen.clear()
        button_zones.clear()

        if pending_is_end:
            # 結局：在背景圖上先畫一個黑色矩形作為底，再顯示 Game Over 文本
            # 黑色矩形：寬 1600、高 300，置中覆蓋中間區域
            pen.goto(-800, 150)  # 左上角 (-1600/2, 300/2)
            pen.color("black")
            pen.begin_fill()
            for _ in range(2):
                pen.forward(1600)
                pen.right(90)
                pen.forward(180)
                pen.right(90)
            pen.end_fill()

            # 在矩形上方顯示 Game Over 文本
            draw_text("=== Game Over ===", -120, 50, size=25, color="burlywood1")
            # draw_text(str(state), -300, -20, size=10, color="yellow", bg_color="#000000")
            wn.update()
            return

        # 還有下一章節，切換 current_node 並重新畫畫面
        if pending_next_node is not None:
            current_node = pending_next_node
        update_screen()
        return

    # 一般章節畫面：判斷點到哪個選項或 Back 按鈕
    for btn in button_zones:
        bx1, by1, bx2, by2, obj = btn
        if bx1 <= x <= bx2 and by2 <= y <= by1:
            # 先處理 Back 按鈕
            if isinstance(obj, dict) and obj.get("__type") == "back":
                if history:
                    last_node_id, prev_state = history.pop()
                    state = prev_state
                    current_node = get_node(nodes, last_node_id)
                    update_screen()
                return

            # 其餘情況為一般劇情選項
            choice = obj
            # 找出這個 choice 在當前節點 choices 中的索引，以便選擇對應 result 背景
            all_choices = current_node.get("choices", [])
            try:
                choice_index = all_choices.index(choice)
            except ValueError:
                choice_index = -1

            # 在狀態被修改之前，先把當前章節與狀態快照存入歷史
            history.append((current_node["id"], state.copy()))

            next_node = apply_choice(choice, state, nodes, current_node_id=current_node["id"])

            # 切換到 result 模式
            is_showing_result = True
            pending_next_node = next_node
            pending_is_end = next_node is None

            pen.clear()
            button_zones.clear()

            # 設定對應 result 背景（若有設定）
            result_bg = get_result_bg(current_node.get("id"), choice_index)
            set_background(result_bg)

            # 在 result 畫面也使用相同的頂部背景條與狀態列 layout
            top_bar_height = 100
            pen.goto(-WIDTH / 2, HEIGHT / 2)
            pen.color("#111111")
            pen.begin_fill()
            for _ in range(2):
                pen.forward(WIDTH)
                pen.right(90)
                pen.forward(top_bar_height)
                pen.right(90)
            pen.end_fill()

            left_x = -WIDTH / 2 + 20

            # 狀態列（與章節畫面一致，同樣上移 20）
            status = build_status_text()
            draw_text(status, left_x, HEIGHT / 2 - 20, size=10, color="burlywood1")

            # 顯示這個選項的 result（如果有），否則提示點擊繼續
            result_y = HEIGHT / 2 - 50
            if "result" in choice and choice["result"]:
                draw_text(choice["result"], left_x, result_y, size=15, color="white")
            else:
                draw_text("(No extra result text) Click to continue...", left_x, result_y, size=14, color="white")

            # 提示文字放在稍下方
            draw_text("(Click to continue)", left_x, result_y - 45, size=12, color="burlywood1")
            wn.update()
            return


def run_gui():
    wn.onscreenclick(on_click)
    update_screen()
    turtle.mainloop()


if __name__ == "__main__":
    run_gui()