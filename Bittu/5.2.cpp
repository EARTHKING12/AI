// # Simple Customer Support Chatbot
// # 5.2    Develop an elementary chatbot for any suitable customer interaction application.

import tkinter as tk
from tkinter import scrolledtext


# Chatbot response logic
def get_response(user_input):
    user_input = user_input.lower()

    if "courses" in user_input:
        return "B.Tech, B.Sc, BBA, MBA, MCA, B.Com"

    elif "fee" in user_input:
        return "B.Tech ₹1,20,000 | BBA ₹75,000 | MBA ₹1,50,000 (per year)"

    elif "eligibility" in user_input:
        return "UG: 10+2 with 50%+\nPG: Graduation with 50%+"

    elif "deadline" in user_input:
        return "Apply by 30 June 2025 | Classes start 1 Sept 2025"

    elif "hostel" in user_input:
        return "Yes, hostel facility is available for boys and girls."

    elif "scholarship" in user_input:
        return "Scholarships are available based on merit."

    elif "contact" in user_input:
        return "Call: +91-9876543210\nEmail: admissions@college.edu"

    elif "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you with admissions?"

    else:
        return "Sorry, I didn't understand. Ask about courses, fees, eligibility, deadlines, hostel, scholarships, or contact."


# Send message
def send_message():
    user_msg = entry.get()

    if user_msg.strip() == "":
        return

    chat_area.insert(tk.END, "You: " + user_msg + "\n")
    response = get_response(user_msg)
    chat_area.insert(tk.END, "Bot: " + response + "\n\n")

    entry.delete(0, tk.END)
    chat_area.yview(tk.END)


# GUI window
root = tk.Tk()
root.title("College Admission Chatbot")
root.geometry("500x500")
root.configure(bg="black")

# Header
header = tk.Label(
    root,
    text="🎓 College Admission Chatbot",
    bg="black",
    fg="white",
    font=("Arial", 16, "bold")
)
header.pack(pady=10)

# Chat area
chat_area = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    width=55,
    height=20,
    bg="black",
    fg="white",
    font=("Arial", 11)
)
chat_area.pack(padx=10, pady=10)

chat_area.insert(
    tk.END,
    "Bot: Hi! Ask me anything about college admissions 😊\n"
)

# Input frame
input_frame = tk.Frame(root, bg="black")
input_frame.pack(pady=10)

entry = tk.Entry(
    input_frame,
    width=40,
    font=("Arial", 12)
)
entry.pack(side=tk.LEFT, padx=5)

send_btn = tk.Button(
    input_frame,
    text="Send",
    command=send_message,
    bg="gray",
    fg="white",
    font=("Arial", 11, "bold")
)
send_btn.pack(side=tk.LEFT)

root.mainloop()