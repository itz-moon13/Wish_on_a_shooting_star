import tkinter as tk
import random
from datetime import datetime

messages = [
    "The universe received it 🌌",
    "The shooting star has been sent to the cosmos! 🌠",
    "Your wish is on its way to the stars! 🌟",
    "The shooting star is soaring through the night sky! 🌠",
    "Your wish is now a part of the universe! 🌌",
    "Energy released into space 🪐",
    "Stars are shining brighter with your wish! ✨",
    "Stars are listening! 🌟"
]


DATA_FILE = "stars.txt"

class ShootingStarApp:
    def __init__(self, root):

        self.root = root 
        self.root.title("Shooting Star Wish 🌟")
        self.root.geometry("360x320")
        self.root.configure(bg="#050816")

        self.canvas = tk.Canvas(root, width=360, height=320, bg="#050816", highlightthickness=0) # type: ignore
        self.canvas.place(x=0, y=0) # type: ignore
        self.star_img = tk.PhotoImage(file="star.png") # type: ignore
        self.star_img = tk.PhotoImage(file="star.png").subsample(23, 23)
        self.twinkle_stars()

        for _ in range(70):
            x = random.randint(0, 360)
            y = random.randint(0, 320)
            self.canvas.create_image(x, y, image=self.star_img) # type: ignore


        title = tk.Label(root, text="Make a Wish on a Shooting Star!", font=("Helvetica", 16, "bold" ), fg="#FFD700", bg="#050816") 
        title.pack(pady=10)

        subtitle = tk.Label(root, text="Release a thought into the universe",
                            fg="#9aa7ff", bg="#050816", font=("Helvetica", 10))
        
        subtitle.pack(pady=5)

        self.entry = tk.Entry(root, width=40, font=("Helvetica", 12))
        self.entry.pack(pady=15)


        self.launch_button = tk.Button(root, text="Launch Star 🌟 ", command= self.launch_star, bg="#FFD700", fg="#050816", font=("Helvetica", 12, "bold"))
        self.launch_button.pack(pady=5)

        self.msg_label = tk.Label(root, text="", fg="#cdd6ff", bg="#050816",
                                  wraplength=300, justify="center", font=("Helvetica", 10))
        self.msg_label.pack(pady=15)

    def launch_star (self):
        text = self.entry.get().strip()
        if not text:
            self.msg_label.config(text="Please enter a wish before launching the star! 🌠")
            return
            
        msg = random.choice(messages)
        self.msg_label.config(text=msg)

        time = datetime.now().strftime("%Y-%m-%d %H:%M")
        with open(DATA_FILE, "a") as f:
            f.write(f"{time} - {text}\n")

        self.entry.delete(0, tk.END)
    def twinkle_stars(self):
    
        for item in self.canvas.find_all():
            if random.random() < 0.1:  # 10% chance to toggle visibility
                current_state = self.canvas.itemcget(item, "state")
                self.canvas.itemconfig(item, state="hidden" if current_state=="normal" else "normal")
        self.root.after(500, self.twinkle_stars)  # repeat every 0.5 sec


root = tk.Tk()
app = ShootingStarApp(root)
root.mainloop()
