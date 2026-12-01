# Magic 8-Ball : Decide Your Fate!

A desktop Magic 8-Ball application built with Python and Tkinter. Type a yes/no question, shake the 8-ball, and get one of the 20 classic answers rendered inside the triangle window.
---

<img width="443" height="688" alt="image" src="https://github.com/user-attachments/assets/4e317551-38df-4d3d-8e13-4d048ce44d76" />


---
## Features
- **Custom Inverted Triangle Text Fitting:** Automatically wraps and scales all 20 classic responses so they fit cleanly inside the 8-ball window without clipping.
- **Smart Re-Shake Prompt:** Displays a **Shake Again** button and guidance prompt whenever the 8-ball returns an uncertain or neutral reply.
- **Keyboard Shortcuts:** Press `Enter` to ask, `Shift + Enter` to add a new line, or type `quit` to exit.
- **Draggable Custom Scrollbar:** Built-in sleek scrollbar supports both mouse wheel scrolling and click-and-drag navigation for longer questions.
- **Console Logging:** Mirrors every question and answer directly to the terminal for easy tracking and testing.

## Requirements
- Python 3.8 or higher
- `Pillow` (`PIL`)

Install `Pillow` using pip:
```bash
pip install pillow
```

## Project Structure
```text
├── main.py            # Main Tkinter application
├── 8ball_blank.png    # Magic 8-ball background image
└── README.md          # Project documentation
```

## How to Run
1. Keep `8ball_blank.png` in the same folder as `main.py`.
2. Run the script from your terminal:
   ```bash
   python main.py
   ```

## Sample Run
```text
(.venv) PS C:\Users\Prav64\PycharmProjects\AscentLabs_Python_Task1> python main.py
=== Magic 8-Ball Started ===
Question: Should I eat non-veg today?
Magic 8-Ball: Reply hazy, try again

Question: Should I eat veg only today?
Magic 8-Ball: Without a doubt

Question: Tofu and veggies?
Magic 8-Ball: Without a doubt

Question: condiments?
Magic 8-Ball: Yes

Question: cold drinks?
Magic 8-Ball: Very doubtful

Question: quit
Exiting Magic 8-Ball. Goodbye!
```
