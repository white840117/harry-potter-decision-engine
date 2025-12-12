import turtle
import os
from story_data import get_story, create_initial_state, apply_choice, get_node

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

is_start_screen = True  # The game starts by default displaying the cover image.
COVER_IMAGE = "Gif/Game-Cover.gif"


button_zones = []  # Hitbox Storage: Stores tuples of (x1, y1, x2, y2, choice_object) for click detection.
is_showing_result = False  # State Flag: Determines if the user is viewing the result of a choice.
pending_next_node = None
pending_is_end = False
is_game_over = False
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
    Draw text with manual word wrapping.
    Turtle does not support automatic line breaks, so we calculate line length manually.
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
        # Dynamically adjust line height based on font size to prevent overlapping of multi-line text.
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
    """
    Filters choices based on the current game state (state dict).
    Maps string keys from story_data (e.g., 'is_slytherin') to lambda functions.
    """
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
    # Logic Mapping: Defines rules for showing/hiding options.
    handlers = {
        "is_slytherin": lambda: house == "Slytherin",
        "is_gryffindor": lambda: house == "Gryffindor",
        "is_ravenclaw": lambda: house == "Ravenclaw",
        "is_gryffindor_or_ravenclaw": lambda: house in ("Gryffindor", "Ravenclaw"),
        "is_slytherin_or_ravenclaw": lambda: house in ("Slytherin", "Ravenclaw"),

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
    # Key format: (Chapter_ID, Choice_Index).
    # Choice_Index maps to the position of the button clicked (0 = Top button).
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
    """
    Main Rendering Loop:
    1. Clear screen & hitboxes.
    2. Draw Background.
    3. Draw UI elements (Top Bar, Status, Text).
    4. Draw Buttons (and register their hitboxes).
    """
    pen.clear()
    button_zones.clear()

    if is_start_screen:
        set_background(COVER_IMAGE)
        # Add a prompt message, such as "Click to Start".
        draw_text("Click anywhere to begin your journey...", -180, -250, size=16, color="burlywood1")
        wn.update()
        # If it's the start screen, after drawing the background, return immediately and don't execute the subsequent game interface drawing.
        return

    # Draw Background
    bg_image = get_background_for_node(current_node)
    set_background(bg_image)

    # 1. Draw the black mask above (Top Bar)
    # Set the height to 90 to ensure it covers the status bar and background of the narrative text, making the text clearer.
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
    # Move it up slightly. (HEIGHT/2 - 30)
    status = build_status_text()
    draw_text(status, left_x, HEIGHT / 2 - 30, size=10, color="burlywood1", limit_chars=130)

    # 3.Story Text
    # move to HEIGHT/2 - 80，Keep a distance from the status text
    draw_text(current_node["text"], left_x, HEIGHT / 2 - 80, size=15, color="white", limit_chars=130)

    # 4. Option button (Choices)
    choices = [c for c in current_node.get("choices", []) if is_choice_visible(c)]

    # Lower the entire button area to prevent it from overlapping with narrative text.
    start_y = -120
    step_y = 65

    for i, choice in enumerate(choices):
        draw_button(-300, start_y - (i * step_y), 600, 55, choice["text"], choice)

    # Draw Back Button
    if history:
        draw_button(WIDTH / 2 - 120, HEIGHT / 2 - 20, 100, 40, "Back", {"__type": "back"})

    wn.update()


def on_click(x, y):
    global current_node, is_showing_result, pending_next_node, pending_is_end, state, history, is_game_over, is_start_screen

    # If the game starts, click to continue.
    if is_start_screen:
        # If on the Start screen, clicking anywhere will close the Start screen.
        is_start_screen = False
        # The screen is redrawn, which then triggers the main game logic (update_screen) and displays Chapter 1.
        update_screen()
        return

    # If the game has ended, click to close the window.
    if is_game_over:
        try:
            wn.bye()
        except turtle.Terminator:  # Explicitly specify the capture of Terminator errors
            pass
        return

    # Phase 1: Result Screen Click -> Proceed to next scene or Game Over.
    if is_showing_result:
        is_showing_result = False
        pen.clear()
        button_zones.clear()

        if pending_is_end:
            # Outcome: First draw a black rectangle as the background on the background image, then display the 'Game Over' text.
            # Black rectangle: width 1600, height 300, centred to cover the middle area
            pen.goto(-800, 150)  # 左上角 (-1600/2, 300/2)
            pen.color("black")
            pen.begin_fill()
            for _ in range(2):
                pen.forward(1600)
                pen.right(90)
                pen.forward(180)
                pen.right(90)
            pen.end_fill()

            # Display the text 'Game Over' above the rectangle
            draw_text("=== Game Over ===", -140, 50, size=25, color="burlywood1")
            # A prompt will appear indicating that you can click to leave.
            draw_text("(Click anywhere to Exit)", -100, 0, size=15, color="gray")
            # Set an end marker so that the next click triggers the close.
            is_game_over = True
            wn.update()
            return

        # There is another chapter; switch the current_node and redraw the screen.
        if pending_next_node is not None:
            current_node = pending_next_node
        update_screen()
        return

    # Phase 2: Normal Scene Click -> Check against button hitboxes.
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
