import tkinter as tk
from tkinter import scrolledtext

# Civil Supervisor Knowledge Base
qa = {
    "what is your name": "I am nishat akhtar, a Civil Supervisor.",
    
    "what do you do": "I supervise construction projects and ensure work is completed according to plans and standards.",
    
    "where do you work": "I work at construction sites, residential projects, commercial buildings, and infrastructure projects.",
    
    "what are your daily responsibilities": "My daily responsibilities include monitoring workers, checking construction quality, ensuring safety, and reporting progress.",
    
    "what qualifications do you need": "A Civil Supervisor usually needs a diploma or degree in Civil Engineering or relevant construction experience.",
    
    "how do you ensure safety on site": "I ensure workers follow safety rules, wear protective equipment, and use tools properly.",
    
    "what tools do you use": "I use measuring tapes, levels, site plans, safety equipment, and project management documents.",
    
    "how do you manage workers": "I assign tasks, monitor performance, solve issues, and ensure teamwork on the construction site.",
    
    "what challenges do you face": "Common challenges include project delays, weather conditions, labor issues, and material shortages.",
    
    "how do you check construction quality": "I inspect materials, monitor workmanship, and ensure compliance with project specifications.",
    
    "what is the importance of site inspection": "Site inspections help identify problems early and maintain construction quality and safety.",
    
    "how do you communicate with engineers": "I provide progress updates, discuss technical issues, and follow engineering instructions.",
    
    "what is your working schedule": "My schedule usually includes full-day site supervision and regular project meetings.",
    
    "what skills are important for a civil supervisor": "Leadership, communication, problem-solving, technical knowledge, and time management are important skills.",
    
    "why did you choose this profession": "I chose this profession because I enjoy construction work and managing projects that create useful structures."
}

# Function to respond
def get_response():
    user_input = entry.get().lower().strip()
    
    chat_window.insert(tk.END, "You: " + entry.get() + "\n")
    
    response = qa.get(
        user_input,
        "Sorry, I can only answer questions related to the Civil Supervisor profession."
    )
    
    chat_window.insert(tk.END, "Bot: " + response + "\n\n")
    
    entry.delete(0, tk.END)
    chat_window.yview(tk.END)

# GUI Window
root = tk.Tk()
root.title("Civil Supervisor Chatbot")
root.geometry("700x500")

# Heading
heading = tk.Label(
    root,
    text="Civil Supervisor Chatbot",
    font=("Arial", 16, "bold")
)
heading.pack(pady=10)

# Chat Window
chat_window = scrolledtext.ScrolledText(
    root,
    width=80,
    height=20,
    wrap=tk.WORD
)
chat_window.pack(padx=10, pady=10)

# Input Frame
frame = tk.Frame(root)
frame.pack(pady=5)

entry = tk.Entry(frame, width=50, font=("Arial", 12))
entry.pack(side=tk.LEFT, padx=5)

send_button = tk.Button(
    frame,
    text="Send",
    command=get_response
)
send_button.pack(side=tk.LEFT)

# Run Application
root.mainloop()