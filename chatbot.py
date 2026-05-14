import tkinter as tk
from tkinter import scrolledtext
from difflib import get_close_matches

# FAQ Responses
faq = {
    "hello": "Hi! ",
    "how are you": "I'm doing great! ",
    "your name": "I am an AI ChatBot ",
    "what is python": "Python is a powerful programming language.",
    "bye": "Goodbye ",
    "what is ai": "AI means Artificial Intelligence."
}

# Send Message Function
def send_message():
    user_message = user_input.get().lower()

    if user_message == "":
        return

    chat_area.config(state=tk.NORMAL)
    chat_area.insert(tk.END, f"You: {user_message}\n")

    matches = get_close_matches(user_message, faq.keys(), n=1, cutoff=0.5)

    if matches:
        bot_response = faq[matches[0]]
    else:
        bot_response = "Sorry, I couldn't understand."

    chat_area.insert(tk.END, f"Bot: {bot_response}\n\n")
    chat_area.config(state=tk.DISABLED)

    user_input.delete(0, tk.END)

# Main Window
root = tk.Tk()
root.title("AI ChatBot")
root.geometry("500x600")
root.configure(bg="#1e1e1e")

# Title
title = tk.Label(
    root,
    text=" AI ChatBot",
    font=("Arial", 20, "bold"),
    bg="#1e1e1e",
    fg="white"
)
title.pack(pady=10)

# Chat Area
chat_area = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    font=("Arial", 12),
    bg="#2b2b2b",
    fg="white",
    insertbackground="white"
)

chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
chat_area.config(state=tk.DISABLED)

# Input Frame
input_frame = tk.Frame(root, bg="#1e1e1e")
input_frame.pack(pady=10)

# Entry Box
user_input = tk.Entry(
    input_frame,
    width=30,
    font=("Arial", 14),
    bg="#2b2b2b",
    fg="white",
    insertbackground="white"
)

user_input.grid(row=0, column=0, padx=10)

# Send Button
send_button = tk.Button(
    input_frame,
    text="Send",
    command=send_message,
    font=("Arial", 12, "bold"),
    bg="#4CAF50",
    fg="white",
    padx=10
)

send_button.grid(row=0, column=1)

# Run App
root.mainloop()