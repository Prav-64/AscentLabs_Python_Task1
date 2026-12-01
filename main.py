import os
import random
import subprocess
import sys
import tkinter as tk

try:
    from PIL import Image, ImageTk
except ImportError:
    print("Pillow not found. Installing automatically...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pillow"])
    from PIL import Image, ImageTk

WIDTH, HEIGHT = 440, 655
CONTENT_WIDTH = 396

FONT_FAMILY = "Segoe UI"
TITLE_FONT = (FONT_FAMILY, 13, "bold")
SUBTITLE_FONT = (FONT_FAMILY, 9)
UI_FONT = (FONT_FAMILY, 11)
UI_FONT_BOLD = (FONT_FAMILY, 11, "bold")

magic_8_ball_responses = [
    "It is certain",
    "It is decidedly so",
    "Without a doubt",
    "Yes definitely",
    "You may rely on it",
    "As I see it, yes",
    "Most likely",
    "Outlook good",
    "Yes",
    "Signs point to yes",
    "Reply hazy, try again",
    "Ask again later",
    "Better not tell you now",
    "Cannot predict now",
    "Concentrate and ask again",
    "Don't count on it",
    "My reply is no",
    "My sources say no",
    "Outlook not so good",
    "Very doubtful",
]

NON_COMMITTAL = set(magic_8_ball_responses[10:15])

CUSTOM_FIT = {
    "Most likely": ("Most\nlikely", 11),
    "It is decidedly so": ("It is\ndecidedly\nso", 10),
    "Cannot predict now": ("Cannot\npredict\nnow", 10),
    "Concentrate and ask again": ("Concentrate\nand ask\nagain", 9),
    "Ask a question first!": ("Ask a\nquestion\nfirst!", 10),
}


def set_ball_text(msg, color="#00FFFF", glow="#071938"):
    if msg in CUSTOM_FIT:
        formatted, size = CUSTOM_FIT[msg]
    elif len(msg) <= 10:
        formatted, size = msg, 12
    else:
        words = msg.split()
        mid = (len(words) + 1) // 2
        formatted = f"{' '.join(words[:mid])}\n{' '.join(words[mid:])}"
        size = 11 if len(msg) <= 18 else 10

    font = (FONT_FAMILY, size, "bold")
    canvas.itemconfig(glow_text, text=formatted, fill=glow, font=font, width=102)
    canvas.itemconfig(main_text, text=formatted, fill=color, font=font, width=102)


def set_reframe_state(is_uncertain):
    if is_uncertain:
        shake_btn.pack(side="left", expand=True, fill="x", padx=6, after=ask_btn)
        canvas.itemconfig(reframe_text, text="Uncertain reply — reframe & ask again")
    else:
        shake_btn.pack_forget()
        canvas.itemconfig(reframe_text, text="")


def update_sleek_scrollbar(first, last):
    sleek_scroll.delete("all")
    start, end = float(first), float(last)
    height = max(sleek_scroll.winfo_height(), 96)
    can_scroll = start > 0.0 or end < 1.0

    track_color = "#e2e8f0" if can_scroll else "#cbd5e1"
    sleek_scroll.create_rectangle(2, 6, 7, height - 6, fill=track_color, outline="")

    if can_scroll:
        sleek_scroll.create_rectangle(2, start * height + 6, 7, end * height - 6, fill="#2563eb", outline="")


def scroll_on_drag(event):
    first, last = text_input.yview()
    thumb = last - first
    if thumb < 1.0:
        track_height = max(sleek_scroll.winfo_height() - 12, 1)
        ratio = (event.y - 6) / track_height - (thumb / 2)
        text_input.yview_moveto(max(0.0, min(1.0 - thumb, ratio)))


def ask_ball():
    question = text_input.get("1.0", "end-1c").strip()
    if question.lower() == "quit":
        print("Question: quit\nExiting Magic 8-Ball. Goodbye!")
        root.destroy()
        return
    if not question:
        set_ball_text("Ask a question first!", "#f87171", "#450a0a")
        return

    answer = random.choice(magic_8_ball_responses)
    set_ball_text(answer)
    set_reframe_state(answer in NON_COMMITTAL)
    print(f"Question: {question}\nMagic 8-Ball: {answer}\n")


def handle_return(event):
    if not (event.state & 0x0001):
        ask_ball()
        return "break"
    return None


def clear_input():
    text_input.delete("1.0", tk.END)
    set_reframe_state(False)
    set_ball_text("")
    text_input.focus()


# --- Window & Background ---
root = tk.Tk()
root.title("Magic 8-Ball")
root.geometry(f"{WIDTH}x{HEIGHT}")
root.resizable(False, False)

img_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "8ball_blank.png")
raw_img = Image.open(img_path).convert("RGB")
scaled_h = int(WIDTH * raw_img.height / raw_img.width)
pil_img = raw_img.resize((WIDTH, scaled_h), Image.Resampling.LANCZOS)
bg_hex = "#%02x%02x%02x" % pil_img.getpixel((10, scaled_h - 10))
bg_photo = ImageTk.PhotoImage(pil_img)

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg=bg_hex, highlightthickness=0)
canvas.pack(fill="both", expand=True)
canvas.create_image(0, 18, image=bg_photo, anchor="nw")

# --- Intro Header ---
canvas.create_text(WIDTH // 2, 24, text="Decide your Fate!", font=TITLE_FONT, fill="#0f172a")
canvas.create_text(
    WIDTH // 2, 45,
    text="Concentrate deeply and let the Magic 8-Ball reveal your answer.",
    font=SUBTITLE_FONT,
    fill="#475569",
)

# --- Triangle Text ---
glow_text = canvas.create_text(WIDTH // 2 + 1, 204, text="", justify="center")
main_text = canvas.create_text(WIDTH // 2, 203, text="", justify="center")

# --- Input Prompt & Textbox ---
canvas.create_text(
    WIDTH // 2, 402,
    text="Ask a yes/no question below (type 'quit' to exit)",
    font=UI_FONT_BOLD,
    fill="#1e293b",
)

box_frame = tk.Frame(root, bg="#cbd5e1", padx=1, pady=1, width=CONTENT_WIDTH, height=104)
box_frame.pack_propagate(False)

inner_box = tk.Frame(box_frame, bg="#ffffff")
inner_box.pack(fill="both", expand=True)

sleek_scroll = tk.Canvas(inner_box, width=12, bg="#ffffff", highlightthickness=0, cursor="hand2")
sleek_scroll.pack(side="right", fill="y", padx=(0, 3))
sleek_scroll.bind("<Button-1>", scroll_on_drag)
sleek_scroll.bind("<B1-Motion>", scroll_on_drag)

text_input = tk.Text(
    inner_box, font=UI_FONT, height=3, wrap="word", bd=0,
    bg="#ffffff", fg="#0f172a", insertbackground="#1e40af",
    padx=14, pady=12, yscrollcommand=update_sleek_scrollbar,
)
text_input.pack(side="left", fill="both", expand=True)
text_input.focus()
text_input.bind("<Return>", handle_return)

canvas.create_window(WIDTH // 2, 424, window=box_frame, anchor="n")
canvas.create_text(
    (WIDTH + CONTENT_WIDTH) // 2, 538,
    text="Press Enter to ask • Shift+Enter for new line",
    font=SUBTITLE_FONT,
    fill="#64748b",
    anchor="e",
)

# --- Reframe Prompt & Buttons ---
reframe_text = canvas.create_text(WIDTH // 2, 560, text="", font=UI_FONT_BOLD, fill="#1e40af")

btn_frame = tk.Frame(root, bg=bg_hex, width=CONTENT_WIDTH, height=48)
btn_frame.pack_propagate(False)

ask_btn = tk.Button(btn_frame, text="Ask", bg="#0f172a", fg="white", font=UI_FONT_BOLD, bd=0, pady=12, cursor="hand2", command=ask_ball)
shake_btn = tk.Button(btn_frame, text="Shake Again", bg="#2563eb", fg="white", font=UI_FONT_BOLD, bd=0, pady=12, cursor="hand2", command=ask_ball)
clear_btn = tk.Button(btn_frame, text="Clear", bg="#e2e8f0", fg="#1e293b", font=UI_FONT_BOLD, bd=0, pady=12, cursor="hand2", command=clear_input)

ask_btn.pack(side="left", expand=True, fill="x", padx=(0, 6))
clear_btn.pack(side="left", expand=True, fill="x", padx=(6, 0))

canvas.create_window(WIDTH // 2, 608, window=btn_frame)
root.after(20, update_sleek_scrollbar, 0.0, 1.0)

print("=== Magic 8-Ball Started ===")
root.mainloop()
