import turtle
import os
from main import get_story, create_initial_state, apply_choice, get_node

WIDTH, HEIGHT = 1200, 675

# ------------ Init Turtle ------------
wn = turtle.Screen()
wn.title("Harry Potter: The Choice of Destiny")
wn.bgcolor("#2b2b2b")
wn.setup(width=WIDTH, height=HEIGHT)
wn.tracer(0)

pen = turtle.Turtle()
pen.hideturtle()
pen.penup()

button_zones = []  # Stores (x1, y1, x2, y2, choice_obj)
is_showing_result = False
pending_next_node = None
pending_is_end = False
history = []

# Load Story
nodes, start_id = get_story()
state = create_initial_state()
current_node = get_node(nodes, start_id)


def build_status_text():
    chapter = current_node.get("id", "?")
    house = state.get("house") or "None"
    intelligence = state.get("intelligence") or "Normal"

    skills = []
    if state.get("has_parseltongue"): skills.append("Parseltongue")
    if state.get("has_potion_bonus"): skills.append("Potion+")
    skills_text = ",".join(skills) if skills else "None"

    friends = []
    if state.get("has_ron"): friends.append("Ron")
    if state.get("has_hermione"): friends.append("Hermione")
    if state.get("has_malfoy"): friends.append("Malfoy")
    friends_text = ",".join(friends) if friends else "None"

    intel_text = "Yes" if state.get("has_dark_intel") else "No"

    return (
        f"Chap: {chapter} | House: {house} | Intel: {intelligence} | "
        f"Skill: {skills_text} | Friend: {friends_text} | Dark Info: {intel_text}"
    )


def set_background(image_file):
    if image_file and os.path.exists(image_file):
        try:
            wn.addshape(image_file)
            wn.bgpic(image_file)
        except Exception:
            wn.bgcolor("#2b2b2b")
    else:
        wn.bgcolor("#2b2b2b")


def draw_text(text, x, y, size=14, color="white", align="left", limit_chars=110):
    """
    Draw text
    """
    pen.goto(x, y)
    pen.color(color)

    # Simple word wrap
    words = text.split(' ')
    lines = []
    current_line = []
    current_len = 0

    for word in words:
        # +1 for the space
        if current_len + len(word) + 1 > limit_chars:
            lines.append(" ".join(current_line))
            current_line = [word]
            current_len = len(word)
        else:
            current_line.append(word)
            current_len += len(word) + 1
    if current_line:
        lines.append(" ".join(current_line))

    for line in lines:
        pen.write(line, align=align, font=("Arial", size, "bold"))
        # 根據字體大小動態調整行高，讓多行文本不重疊
        pen.sety(pen.ycor() - (size + 12))


def draw_button(x, y, w, h, text, choice_obj):
    # Draw Button Rect
    pen.goto(x, y)
    pen.color("#1E1E1E")
    pen.begin_fill()
    for _ in range(2):
        pen.forward(w)
        pen.right(90)
        pen.forward(h)
        pen.right(90)
    pen.end_fill()

    # Draw Text
    text_y = y - (h / 2 + 8)
    text_x = x + 20

    # Adjust for 'Back' button
    if isinstance(choice_obj, dict) and choice_obj.get("__type") == "back":
        text_x = x + (w / 2) - 15  # Center-ish

    pen.goto(text_x, text_y)
    pen.color("white")
    pen.write(text, align="left", font=("Arial", 12, "bold"))

    button_zones.append((x, y, x + w, y - h, choice_obj))


def is_choice_visible(choice):
    cond = choice.get("condition")
    if not cond:
        return True

    house = state.get("house")
    intel = state.get("intelligence")
    has_ron = state.get("has_ron")
    has_hermione = state.get("has_hermione")
    has_potion = state.get("has_potion_bonus")
    has_parsel = state.get("has_parseltongue")
    has_intel = state.get("has_dark_intel")

    handlers = {
        "is_slytherin": lambda: house == "Slytherin",
        "is_gryffindor": lambda: house == "Gryffindor",
        "is_ravenclaw": lambda: house == "Ravenclaw",
        "is_gryffindor_or_ravenclaw": lambda: house in ("Gryffindor", "Ravenclaw"),

        "has_parseltongue": lambda: has_parsel is True,
        "has_ron": lambda: has_ron is True,
        "no_ron": lambda: not has_ron,
        "has_hermione": lambda: has_hermione is True,
        "no_hermione": lambda: not has_hermione,

        # New Logic Handlers for CH9
        "no_ron_high_intel": lambda: (not has_ron) and (intel == "High"),
        "no_ron_normal_intel": lambda: (not has_ron) and (intel != "High"),
        "no_hermione_potion_bonus": lambda: (not has_hermione) and (has_potion is True),

        "secret_end_available": lambda: has_parsel and has_intel,
    }

    check = handlers.get(cond)
    return check() if check else True


def get_background_for_node(node):
    node_id = node.get("id")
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


def get_result_bg(node_id, choice_index):
    key = (node_id, choice_index)
    bg_map = {
        # CH1
        ("CH1", 0): "Gif/CH1-A.gif",
        ("CH1", 1): "Gif/CH1-B.gif",
        ("CH1", 2): "Gif/CH1-C.gif",
        # CH2
        ("CH2", 0): "Gif/CH2-A.gif",
        ("CH2", 1): "Gif/CH2-B.gif",
        # CH3
        ("CH3", 0): "Gif/CH3-A.gif",
        ("CH3", 1): "Gif/CH3-B.gif",
        ("CH3", 2): "Gif/CH3-C.gif",
        # CH4
        ("CH4", 0): "Gif/CH4-A.gif",
        ("CH4", 1): "Gif/CH4-B.gif",
        ("CH4", 2): "Gif/CH4-C.gif",
        # CH5
        ("CH5", 0): "Gif/CH5-A.gif",
        ("CH5", 1): "Gif/CH5-B.gif",
        ("CH5", 2): "Gif/CH5-C.gif",
        # CH6
        ("CH6", 0): "Gif/CH6-A.gif",
        ("CH6", 1): "Gif/CH6-B.gif",
        # CH7
        ("CH7", 0): "Gif/CH7-1A.gif",
        ("CH7", 1): "Gif/CH7-1B.gif",
        ("CH7", 2): "Gif/CH7-2A.gif",
        ("CH7", 3): "Gif/CH7-2B.gif",
        # CH8
        ("CH8", 0): "Gif/CH8-A.gif",
        ("CH8", 1): "Gif/CH8-B.gif",  # Parseltongue moved to index 1
        ("CH8", 2): "Gif/CH8-C.gif",  # Attack/Die
        # CH9_1
        ("CH9_1", 0): "Gif/CH9-PART1-S1-A.gif",  # With Ron
        ("CH9_1", 1): "Gif/CH9-PART1-S2-A1.gif",  # Solo High Intel
        ("CH9_1", 2): "Gif/CH9-PART1-S2-A2.gif",  # Solo Normal Intel
        ("CH9_1", 3): "Gif/CH9-PART1-S2-B.gif",  # Cheat
        # CH9_2
        ("CH9_2", 0): "Gif/CH9-PART2-S1.gif",  # Hermione
        ("CH9_2", 1): "Gif/CH9-PART2-S2-B.gif",  # Potion Bonus
        ("CH9_2", 2): "Gif/CH9-PART2-S2-A.gif",  # Random
        # CH10
        ("CH10", 0): "Gif/CH10-S1-A.gif",
        ("CH10", 1): "Gif/CH10-S1-B.gif",
        ("CH10", 2): "Gif/CH10-S2-A.gif",
        ("CH10", 3): "Gif/CH10-S2-B.gif",
        ("CH10", 4): "Gif/CH10-SPECIAL.gif",
    }
    return bg_map.get(key)


def update_screen():
    pen.clear()
    button_zones.clear()

    # Draw Background
    bg_image = get_background_for_node(current_node)
    set_background(bg_image)

    # 1. 繪製上方黑色遮罩 (Top Bar)
    # 高度設為 90，確保能蓋住狀態列和劇情文字的背景，讓文字更清楚
    top_bar_height = 90
    pen.goto(-WIDTH / 2, HEIGHT / 2)
    pen.color("#111111")
    pen.begin_fill()
    for _ in range(2):
        pen.forward(WIDTH)
        pen.right(90)
        pen.forward(top_bar_height)
        pen.right(90)
    pen.end_fill()

    left_x = -WIDTH / 2 + 30

    # 2. 狀態列 (Status Text)
    # 稍微往上移一點 (HEIGHT/2 - 30)
    status = build_status_text()
    draw_text(status, left_x, HEIGHT / 2 - 30, size=10, color="burlywood1", limit_chars=130)

    # 3. 劇情文字 (Story Text)
    # 往下移到 HEIGHT/2 - 80，與狀態列拉開距離
    draw_text(current_node["text"], left_x, HEIGHT / 2 - 80, size=15, color="white", limit_chars=130)

    # 4. 選項按鈕 (Choices)
    choices = [c for c in current_node.get("choices", []) if is_choice_visible(c)]

    # 讓按鈕區整體下移，避免撞到劇情文字
    start_y = -120
    step_y = 65

    for i, choice in enumerate(choices):
        draw_button(-300, start_y - (i * step_y), 600, 55, choice["text"], choice)

    # Draw Back Button
    if history:
        draw_button(WIDTH / 2 - 120, HEIGHT / 2 - 20, 100, 40, "Back", {"__type": "back"})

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

    # Normal Screen Logic
    for btn in button_zones:
        bx1, by1, bx2, by2, obj = btn
        if bx1 <= x <= bx2 and by2 <= y <= by1:

            # Back Button
            if isinstance(obj, dict) and obj.get("__type") == "back":
                if history:
                    last_id, last_state = history.pop()
                    state = last_state
                    current_node = get_node(nodes, last_id)
                    update_screen()
                return

            # Choice Button
            choice = obj

            raw_choices = current_node.get("choices", [])
            idx = raw_choices.index(choice) if choice in raw_choices else -1

            history.append((current_node["id"], state.copy()))

            next_node = apply_choice(choice, state, nodes)

            is_showing_result = True
            pending_next_node = next_node
            pending_is_end = (next_node is None)

            pen.clear()
            button_zones.clear()

            res_bg = get_result_bg(current_node["id"], idx)
            set_background(res_bg)

            # Draw Top Bar for Result
            pen.goto(-WIDTH / 2, HEIGHT / 2)
            pen.color("#111111")
            pen.begin_fill()
            for _ in range(2):
                pen.forward(WIDTH)
                pen.right(90)
                pen.forward(90)  # Match normal screen (The Top Bar)
                pen.right(90)
            pen.end_fill()

            left_x = -WIDTH / 2 + 30
            status = build_status_text()
            draw_text(status, left_x, HEIGHT / 2 - 30, size=10, color="burlywood1", limit_chars=130)

            res_text = choice.get("result", "...")
            draw_text(res_text, left_x, HEIGHT / 2 - 60, size=15, color="yellow", limit_chars=90)
            draw_text("(Click anywhere to continue)", left_x, HEIGHT / 2 - 80, size=12, color="gray")

            wn.update()
            return


def run_gui():
    wn.onscreenclick(on_click)
    update_screen()
    turtle.mainloop()
