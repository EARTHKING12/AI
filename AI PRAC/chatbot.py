import tkinter as tk
from tkinter import scrolledtext

# ---------------- BOT RESPONSES ----------------

responses = {
    "hi": "Hello! Welcome to Travel Guide Chatbot.",
    "hello": "Hi! How can I help you?",
    "goa": "Goa is famous for beaches and nightlife.",
    "kashmir": "Kashmir is famous for mountains and snow.",
    "hotel": "Hotels start from Rs.1500 per night.",
    "food": "Try local street food and famous dishes.",
    "transport": "You can travel by bus, train or flight.",
    "budget": "Travel budget starts from Rs.5000.",
    "bye": "Thank you! Have a safe journey."
}

# ---------------- SEND MESSAGE ----------------

def send_message():

    user_message = entry_box.get().lower()

    if user_message == "":
        return

    # Show user message
    chat_area.insert(
        tk.END,
        "You: " + user_message + "\n"
    )

    # Bot response
    reply = responses.get(
        user_message,
        "Sorry, I don't understand."
    )

    # Show bot reply
    chat_area.insert(
        tk.END,
        "Bot: " + reply + "\n\n"
    )

    # Clear entry
    entry_box.delete(0, tk.END)

    # Auto scroll
    chat_area.yview(tk.END)

    # Exit
    if user_message == "bye":
        root.after(2000, root.destroy)

# ---------------- GUI WINDOW ----------------

root = tk.Tk()

root.title("Travel Guide Chatbot")

root.geometry("600x500")

root.config(bg="skyblue")

# ---------------- TITLE ----------------

title = tk.Label(
    root,
    text="TRAVEL GUIDE CHATBOT",
    font=("Arial", 18, "bold"),
    bg="skyblue"
)

title.pack(pady=10)

# ---------------- CHAT AREA ----------------

chat_area = scrolledtext.ScrolledText(
    root,
    width=65,
    height=20,
    font=("Arial", 11)
)

chat_area.pack(pady=10)

chat_area.insert(
    tk.END,
    "Bot: Hello! I am your Travel Guide.\n\n"
)

# ---------------- ENTRY FRAME ----------------

frame = tk.Frame(root, bg="skyblue")

frame.pack(pady=10)

# ---------------- ENTRY BOX ----------------

entry_box = tk.Entry(
    frame,
    width=40,
    font=("Arial", 12)
)

entry_box.grid(row=0, column=0, padx=10)

# ---------------- SEND BUTTON ----------------

send_button = tk.Button(
    frame,
    text="Send",
    command=send_message,
    bg="green",
    fg="white",
    font=("Arial", 12, "bold")
)

send_button.grid(row=0, column=1)

# ---------------- MAIN LOOP ----------------

root.mainloop()