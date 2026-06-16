
import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator

def translate_text():
    text = input_text.get("1.0", tk.END).strip()

    if not text:
        messagebox.showwarning("Warning", "Please enter some text.")
        return

    source = source_lang.get()
    target = target_lang.get()

    try:
        translated = GoogleTranslator(
            source=source,
            target=target
        ).translate(text)

        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)

    except Exception as e:
        messagebox.showerror("Error", str(e))

root = tk.Tk()
root.title("Language Translation Tool")
root.geometry("700x500")

title = tk.Label(
    root,
    text="Language Translation Tool",
    font=("Arial", 16, "bold")
)
title.pack(pady=10)

frame = tk.Frame(root)
frame.pack()

tk.Label(frame, text="Source Language").grid(row=0, column=0, padx=10)

source_lang = ttk.Combobox(
    frame,
    values=["auto", "en", "hi", "te", "ta", "fr", "de", "es"],
    width=15
)
source_lang.current(0)
source_lang.grid(row=0, column=1)

tk.Label(frame, text="Target Language").grid(row=0, column=2, padx=10)

target_lang = ttk.Combobox(
    frame,
    values=["en", "hi", "te", "ta", "fr", "de", "es"],
    width=15
)
target_lang.current(1)
target_lang.grid(row=0, column=3)

tk.Label(root, text="Enter Text").pack(pady=5)

input_text = tk.Text(root, height=8, width=80)
input_text.pack()

translate_button = tk.Button(
    root,
    text="Translate",
    command=translate_text,
    bg="lightblue"
)
translate_button.pack(pady=10)

tk.Label(root, text="Translated Text").pack()

output_text = tk.Text(root, height=8, width=80)
output_text.pack()

root.mainloop()
