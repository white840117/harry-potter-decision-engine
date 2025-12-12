⚡ Harry Potter: Decisions of Destiny
"It is our choices, Harry, that show what we truly are, far more than our abilities." — Albus Dumbledore

Version: 3.2 (Final Revised) Language: Python 3 (Turtle Graphics)

📖 Introduction
This is an interactive visual novel developed using Python's standard turtle module. Players assume the role of Harry Potter during his first year at Hogwarts, facing a series of choices that shape his destiny.

The project adopts a Model-View-Controller (MVC) architectural pattern, completely separating story data, game logic, and the graphical interface to ensure high extensibility and clean code structure.

🎮 Features
*Multiple Endings System: Includes a True End, Bad Ends, Villain End (Dark Wizard path), Rival End (Independent faction), and a hidden Secret End.
*House Branching Paths: Supports distinct storylines and gameplay mechanics for Gryffindor, Slytherin, and Ravenclaw.
*RPG Status Management: Tracks player stats such as Intelligence, Special Skills (Parseltongue, Potions), and Companion Bonds (Ron, Hermione, Malfoy).
*Visual Interface: Features a custom-built button system, dynamic background support (GIFs), and a real-time status bar.

📂 Project Structure
This project has been refactored to follow a modular design:
Plaintext
Harry-Potter-Game/
├── main.py           # [Entry Point] Application entry script; launches the game.
├── test_gui.py       # [View] Graphical Interface layer; handles Turtle rendering and mouse events.
├── story_data.py     # [Model/Logic] Core data layer; contains all story nodes and state management logic.
├── Gif/              # [Assets] Stores all game background images (.gif).
└── README.md         # Project documentation.

🚀 How to Run
Prerequisites
*Python 3.x
*Standard Libraries only (No pip installation required):
  *turtle
  *os
Launch Command
Run the following command in your terminal or VS Code:

python main.py

🛠️ Development & Expansion
If you wish to modify the plot or add new chapters, simply edit story_data.py. There is no need to alter the GUI code.

Example: Adding a New Story Node
Add a new entry to the nodes dictionary inside the build_story() function:

nodes["CH_NEW"] = {
    "id": "CH_NEW",
    "text": "Description of the new story scene...",
    "choices": [
        {
            "text": "Option A Text",
            "result": "Result text after selection",
            "next_id": "CH_NEXT",   # The ID of the next node
            "effect": some_function, # (Optional) Function to trigger state changes
            "condition": "has_ron"   # (Optional) Condition required to see this option
        }
    ]
}

🕹️ Controls
*Left Mouse Click: Click on options to make decisions.
*Back Button: Returns to the previous decision point (useful for testing different routes).
*Status Bar: Displays the current House, Intelligence, Skills, and Companion status in the center of the screen.

📝 Changelog
v3.2: Code refactoring (Logic/View separation); fixed the Ravenclaw ending bug.

v3.0: Added the Secret Ending and the Ravenclaw route.

v2.0: Implemented the GUI and background image support.

Created by John Lo, Xiaoding Xu, ZICHU NAN, Yuchen MAO - Information MS, UW-Madison
