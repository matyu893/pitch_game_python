import tkinter as tk
import random
import numpy as np
import sounddevice as sd

# A = 442Hz 固定
A4_FREQ = 442.0
SAMPLE_RATE = 44100
DURATION = 1.2

# 12音すべて
NOTES = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"]

# Aから見た半音差
SEMITONES_FROM_A = {
    "C": -9,
    "Db": -8,
    "D": -7,
    "Eb": -6,
    "E": -5,
    "F": -4,
    "Gb": -3,
    "G": -2,
    "Ab": -1,   # 追加
    "A": 0,
    "Bb": 1,
    "B": 2,
}

current_note = None


def note_to_freq(note):
    return A4_FREQ * (2 ** (SEMITONES_FROM_A[note] / 12))


def play_tone(freq):
    t = np.linspace(0, DURATION, int(SAMPLE_RATE * DURATION), False)

    # サイン波
    wave = np.sin(2 * np.pi * freq * t)

    # 音量調整
    wave *= 0.3

    sd.play(wave, SAMPLE_RATE)
    sd.wait()


def start_game():
    global current_note
    current_note = random.choice(NOTES)
    freq = note_to_freq(current_note)

    result_label.config(text="この音は何？")
    play_tone(freq)


def answer(note):
    if current_note is None:
        result_label.config(text="まずスタートを押してください")
        return

    if note == current_note:
        result_label.config(text=f"正解！ {current_note}")
    else:
        result_label.config(text=f"不正解。正解は {current_note}")


root = tk.Tk()
root.title("音程当てゲーム")
root.geometry("400x250")

# 上部：スタートボタン
start_button = tk.Button(
    root,
    text="スタート",
    font=("Arial", 24),
    command=start_game
)
start_button.pack(pady=20)

# 中央：結果表示
result_label = tk.Label(
    root,
    text="スタートを押してください",
    font=("Arial", 18)
)
result_label.pack(pady=10)

# 下部ボタン
button_frame = tk.Frame(root)
button_frame.pack(side=tk.BOTTOM, pady=5)

# 2列（2行）に分ける
cols = 6

for i, note in enumerate(NOTES):
    row = i // cols   # 0 or 1
    col = i % cols

    btn = tk.Button(
        button_frame,
        text=note,
        font=("Arial", 14),
        width=2,
        command=lambda n=note: answer(n)
    )
    btn.grid(row=row, column=col, padx=4, pady=4)

root.mainloop()