import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import random
import os

# ---------------- Main Window ----------------
window = tk.Tk()
window.title("Yummy Search - Chef Kitty")
window.geometry("800x700")
window.configure(bg="#FFF5E1")  # pastel background
window.resizable(False, False)

# ---------------- Paw cursor ----------------
window.config(cursor="hand2")  # hand cursor like a paw

# ---------------- Confetti Background ----------------
confetti_colors = ["#FFB6B9", "#6BCB77", "#FFD93D", "#4D96FF", "#FF6B6B", "#C77DFF"]

canvas = tk.Canvas(window, width=800, height=700, bg="#FFF5E1", highlightthickness=0)
canvas.pack(fill="both", expand=True)

# Generate confetti dots
for _ in range(100):
    x, y = random.randint(0, 800), random.randint(0, 700)
    size = random.randint(5, 15)
    color = random.choice(confetti_colors)
    canvas.create_oval(x, y, x+size, y+size, fill=color, outline="")

# ---------------- Welcome Frame ----------------
welcome_frame = tk.Frame(window, bg="#FFF5E1")
welcome_frame.place(relwidth=1, relheight=1)

# Cat Image with fallback
cat_path = "cat_chef.png"
if os.path.exists(cat_path):
    cat_img = Image.open(cat_path)
    cat_img = cat_img.resize((250, 250))  # adjust size
    cat_photo = ImageTk.PhotoImage(cat_img)
    cat_label = tk.Label(welcome_frame, image=cat_photo, bg="#FFF5E1")
    cat_label.pack(pady=20)
else:
    cat_label = tk.Label(welcome_frame, text="🐱 Chef Kitty Here!", font=("Arial", 32, "bold"),
                         bg="#FFF5E1", fg="#FF6B6B")
    cat_label.pack(pady=50)

# Greeting Text
greet_label = tk.Label(welcome_frame, text="Hello! I'm Chef Kitty!", 
                       font=("Arial", 28, "bold"), fg="#FF6B6B", bg="#FFF5E1")
greet_label.pack(pady=10)

# Start Button
def start_app():
    welcome_frame.place_forget()
    search_frame.place(relwidth=1, relheight=1)

start_btn = tk.Button(welcome_frame, text="Start...", font=("Arial", 22, "bold"), 
                      bg="#6BCB77", fg="white", cursor="hand2", command=start_app)
start_btn.pack(pady=20)

# ---------------- Search Frame ----------------
search_frame = tk.Frame(window, bg="#FDF6F0")  # pastel background

# Rainbow welcome label
label_text = "Yummy Search"
colors = ["#FFB6B9", "#6BCB77", "#FFD93D", "#4D96FF", "#FF6B6B", "#C77DFF"]

label_frame = tk.Frame(search_frame, bg="#FDF6F0")
label_frame.pack(pady=20)

for i, char in enumerate(label_text):
    tk.Label(label_frame, text=char, font=("Arial", 28, "bold"), fg=colors[i % len(colors)], bg="#FDF6F0").pack(side="left")

# Search Entry
search_entry = tk.Entry(search_frame, width=30, font=("Arial", 18))
search_entry.insert(0, "What are you looking for?")
search_entry.pack(pady=20)

# Placeholder disappears on hover
def on_hover(event):
    if search_entry.get() == "What are you looking for?":
        search_entry.delete(0, tk.END)

search_entry.bind("<Enter>", on_hover)

# Frame for Results
results_frame = tk.Frame(search_frame, bg="#FDF6F0")
results_frame.pack(pady=20)

# ---------------- Dishes Database ----------------
dishes = [
    {"name": "Pizza", "emoji": "🍕", "country": "Italy", "ingredients": "Dough, Tomato, Cheese, Toppings", "flavor": "Savory"},
    {"name": "Burger", "emoji": "🍔", "country": "USA", "ingredients": "Bun, Beef Patty, Lettuce, Tomato, Cheese", "flavor": "Savory"},
    {"name": "Sushi", "emoji": "🍣", "country": "Japan", "ingredients": "Rice, Fish, Seaweed", "flavor": "Umami"},
    {"name": "Cake", "emoji": "🍰", "country": "France", "ingredients": "Flour, Sugar, Eggs, Butter", "flavor": "Sweet"},
    {"name": "Pasta", "emoji": "🍝", "country": "Italy", "ingredients": "Pasta, Sauce, Cheese", "flavor": "Savory"},
    {"name": "Salad", "emoji": "🥗", "country": "Various", "ingredients": "Lettuce, Veggies, Dressing", "flavor": "Fresh"},
    {"name": "Ice Cream", "emoji": "🍨", "country": "Various", "ingredients": "Milk, Sugar, Flavoring", "flavor": "Sweet"}
]

# ---------------- Search Function ----------------
def do_search():
    user_input = search_entry.get().strip().lower()
    
    # Clear previous results
    for widget in results_frame.winfo_children():
        widget.destroy()
    
    if user_input == "" or user_input == "what are you looking for?":
        messagebox.showwarning("Empty Search", "Please type something before searching!")
        return

    filtered = [dish for dish in dishes if user_input in dish["name"].lower()]
    
    if not filtered:
        tk.Label(results_frame, text="No matching dishes found 😔", font=("Arial", 18), fg="black", bg="#FDF6F0").pack(anchor="w")
    else:
        pastel_colors = ["#FFB6B9", "#6BCB77", "#FFD93D", "#4D96FF", "#FF6B6B", "#C77DFF"]
        for i, dish in enumerate(filtered):
            def show_info(d=dish):
                info = f"Country: {d['country']}\nIngredients: {d['ingredients']}\nFlavor: {d['flavor']}"
                messagebox.showinfo(d['name'], info)
            
            btn = tk.Button(results_frame, text=f"{dish['emoji']} {dish['name']}", 
                            font=("Arial", 18, "bold"), fg="white", 
                            bg=pastel_colors[i % len(pastel_colors)], command=show_info,
                            cursor="hand2")
            btn.pack(anchor="w", pady=5)

    # Reset search box
    search_entry.delete(0, tk.END)
    search_entry.insert(0, "What are you looking for?")

# ---------------- Buttons ----------------
search_button = tk.Button(search_frame, text="Search", font=("Arial", 18, "bold"), 
                          bg="#FF6B6B", fg="white", command=do_search, cursor="hand2")
search_button.pack(pady=10)

def clear_search():
    search_entry.delete(0, tk.END)
    search_entry.insert(0, "What are you looking for?")
    for widget in results_frame.winfo_children():
        widget.destroy()

clear_button = tk.Button(search_frame, text="Clear", font=("Arial", 18, "bold"), 
                         bg="#6BCB77", fg="white", command=clear_search, cursor="hand2")
clear_button.pack(pady=5)

# ---------------- Run App ----------------
window.mainloop()
