import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import random
import winsound

# -----------------------------
# WINDOW
# -----------------------------
root = tk.Tk()
root.title("🐶 Doom Scrolling Stopper")
root.geometry("900x700")
root.configure(bg="#EAE6E1")

# -----------------------------
# TIMER VARIABLES
# -----------------------------
TOTAL_TIME = 300
time_left = TOTAL_TIME
timer_running = False

# -----------------------------
# STATS
# -----------------------------
daily_sessions = 0

# -----------------------------
# QUOTES
# -----------------------------
quotes = [
    "Stay focused. Your future self is watching 👀",
    "Small breaks lead to big productivity 💡",
    "Discipline beats motivation 🔥",
    "You are stronger than distractions 🧠",
    "Progress > Perfection 📈"
]

# -----------------------------
# SOUND (UPDATED FILE NAME)
# -----------------------------
def play_start_sound():
    winsound.PlaySound(
        "hahaha.wav",
        winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_NODEFAULT
    )

def play_end_sound():
    winsound.PlaySound(
        "hahaha.wav",
        winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_NODEFAULT
    )

# -----------------------------
# GIF
# -----------------------------
gif_frames = []
gif_index = 0

def load_gif(path):
    frames = []
    gif = Image.open(path)

    try:
        while True:
            frame = gif.copy().resize((220, 220))
            frames.append(ImageTk.PhotoImage(frame))
            gif.seek(len(frames))
    except EOFError:
        pass

    return frames

def animate_gif():
    global gif_index

    if gif_frames:
        gif_label.config(image=gif_frames[gif_index])
        gif_index = (gif_index + 1) % len(gif_frames)

    root.after(120, animate_gif)

# -----------------------------
# TIMER
# -----------------------------
def update_timer():
    global time_left, timer_running, daily_sessions

    minutes = time_left // 60
    seconds = time_left % 60
    timer_label.config(text=f"{minutes:02}:{seconds:02}")

    progress = (TOTAL_TIME - time_left) / TOTAL_TIME * 100
    progress_bar["value"] = progress

    if time_left > 0 and timer_running:
        time_left -= 1
        root.after(1000, update_timer)
    else:
        timer_running = False
        start_btn.config(state="normal")
        quote_label.config(text="🎉 Break Complete! Great job!")
        play_end_sound()

        daily_sessions += 1
        stats_label.config(text=f"Today's Breaks: {daily_sessions}")

# -----------------------------
# START
# -----------------------------
def start_timer():
    global timer_running

    if not timer_running:
        timer_running = True
        start_btn.config(state="disabled")
        play_start_sound()
        update_timer()

# -----------------------------
# STOP
# -----------------------------
def stop_timer():
    global timer_running

    timer_running = False
    start_btn.config(state="normal")

# -----------------------------
# QUOTES
# -----------------------------
def change_quote():
    quote_label.config(text=random.choice(quotes))

# -----------------------------
# DARK MODE
# -----------------------------
dark_mode = False

def toggle_theme():
    global dark_mode

    dark_mode = not dark_mode

    if dark_mode:
        root.configure(bg="#121212")
        card.configure(bg="#1E1E1E")

        title.config(bg="#1E1E1E", fg="white")
        timer_label.config(bg="#1E1E1E", fg="#FF6B6B")
        quote_label.config(bg="#1E1E1E", fg="#CCCCCC")
        gif_label.config(bg="#1E1E1E")
        stats_label.config(bg="#1E1E1E", fg="#4CAF50")

    else:
        root.configure(bg="#EAE6E1")
        card.configure(bg="white")

        title.config(bg="white", fg="#333")
        timer_label.config(bg="white", fg="#E63946")
        quote_label.config(bg="white", fg="#555")
        gif_label.config(bg="white")
        stats_label.config(bg="white", fg="#2A9D8F")

# -----------------------------
# CARD UI
# -----------------------------
card = tk.Frame(root, bg="white")
card.place(relx=0.5, rely=0.5, anchor="center", width=600, height=650)

# -----------------------------
# TITLE
# -----------------------------
title = tk.Label(
    card,
    text="🐶 Doom Scrolling Stopper",
    font=("Arial", 22, "bold"),
    bg="white",
    fg="#333"
)
title.pack(pady=10)

# -----------------------------
# STATS
# -----------------------------
stats_label = tk.Label(
    card,
    text="Today's Breaks: 0",
    font=("Arial", 12, "bold"),
    bg="white",
    fg="#2A9D8F"
)
stats_label.pack()

# -----------------------------
# GIF
# -----------------------------
gif_frames = load_gif("dog drum.gif")

gif_label = tk.Label(card, bg="white")
gif_label.pack(pady=10)

animate_gif()

# -----------------------------
# TIMER
# -----------------------------
timer_label = tk.Label(
    card,
    text="05:00",
    font=("Arial", 28, "bold"),
    bg="white",
    fg="#E63946"
)
timer_label.pack(pady=5)

# -----------------------------
# PROGRESS BAR
# -----------------------------
progress_bar = ttk.Progressbar(card, length=400, mode="determinate")
progress_bar.pack(pady=10)

# -----------------------------
# QUOTES
# -----------------------------
quote_label = tk.Label(
    card,
    text=random.choice(quotes),
    font=("Arial", 11),
    bg="white",
    fg="#555",
    wraplength=450,
    justify="center"
)
quote_label.pack(pady=10)

tk.Button(card, text="New Quote 💬", command=change_quote).pack(pady=5)

# -----------------------------
# BUTTONS
# -----------------------------
start_btn = tk.Button(
    card,
    text="Start Break",
    command=start_timer,
    bg="#2A9D8F",
    fg="white",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=8
)
start_btn.pack(pady=5)

tk.Button(card, text="Stop", command=stop_timer, bg="#F4A261").pack(pady=5)

tk.Button(card, text="🌙 Toggle Dark Mode", command=toggle_theme, bg="#444", fg="white").pack(pady=5)

tk.Button(card, text="Exit", command=root.destroy, bg="#E76F51", fg="white").pack(pady=5)

# -----------------------------
# RUN APP
# -----------------------------
root.mainloop()