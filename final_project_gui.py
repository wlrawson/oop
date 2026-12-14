
from PIL import Image, ImageTk

import random
import tkinter as tk
from tkinter import messagebox
import os

# Find the project folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Main window
root = tk.Tk()
root.title("Uncharted")
root.attributes("-fullscreen", True)
root.configure(bg="#171C27")

root.bind("<Escape>", lambda event: root.attributes("-fullscreen", False))

# Main layout
main_frame = tk.Frame(root, bg="#171C27")
main_frame.pack(fill="both", expand=True, padx=10, pady=10)

# Sidebar
side_frame = tk.Frame(
    main_frame,
    bg="#252B38",
    width=270
)
side_frame.pack(side="right", fill="y", padx=(5, 0))
side_frame.pack_propagate(False)

# Player stats
stats_title = tk.Label(
    side_frame,
    text="PLAYER STATS",
    font=("Georgia", 16, "bold"),
    fg="#E8C56A",
    bg="#252B38"
)
stats_title.pack(pady=15)

stats = tk.Label(
    side_frame,
    text="Health: 100\nGold: 20\nArmour: 0\nPotions: 0",
    font=("Georgia", 12),
    fg="white",
    bg="#252B38",
    justify="left"
)
stats.pack(pady=10)

# Player inventory and currency
player_gold = 20
player_potions = 0

def update_stats():
    stats.configure(
        text=f"Health: 100\nGold: {player_gold}\nArmour: 0\nPotions: {player_potions}"
    )

# Announcements
announcement_title = tk.Label(
    side_frame,
    text="ANNOUNCEMENTS",
    font=("Georgia", 16, "bold"),
    fg="#E8C56A",
    bg="#252B38"
)
announcement_title.pack(pady=20)

announcements = tk.Label(
    side_frame,
    text="Welcome to Uncharted!\nYour adventure begins...",
    font=("Georgia", 11),
    fg="white",
    bg="#252B38",
    wraplength=230
)
announcements.pack(pady=10)

# Main game area
map_frame = tk.Frame(main_frame, bg="#344638")
map_frame.pack(side="left", fill="both", expand=True, padx=(0, 5))

map_title = tk.Label(
    map_frame,
    text="WORLD MAP",
    font=("Georgia", 20, "bold"),
    fg="#E8C56A",
    bg="#344638"
)
map_title.pack(pady=8)

# Location information
locations = {
    "Forest": "A vast woodland filled with hidden paths and dangers.",
    "Village": "A small settlement where travelers gather and trade.",
    "Castle": "An ancient fortress hiding powerful enemies and treasure.",
    "Cave": "A dark underground passage filled with mysteries."
}

current_location = "None"
location_screen = None

# Location screen
def show_location(location):
    global location_screen

    map_label.pack_forget()

    map_title.configure(text=location.upper())

    location_screen = tk.Frame(
        map_frame,
        bg="#344638"
    )
    location_screen.pack(fill="both", expand=True, padx=30, pady=20)

    # Location name
    tk.Label(
        location_screen,
        text=location.upper(),
        font=("Georgia", 30, "bold"),
        fg="#E8C56A",
        bg="#344638"
    ).pack(pady=20)

    # Description
    tk.Label(
        location_screen,
        text=locations[location],
        font=("Georgia", 14),
        fg="white",
        bg="#344638",
        wraplength=650
    ).pack(pady=15)

    # Event message
    event_message = tk.Label(
        location_screen,
        text="You arrive at your destination.\nWhat would you like to do?",
        font=("Georgia", 13),
        fg="#F0E5C8",
        bg="#344638",
        wraplength=650,
        justify="center"
    )
    event_message.pack(pady=30)

    # Location actions
    def explore():
        event_message.configure(
            text="You venture deeper into the area...\nYour adventure continues."
        )
        announcements.configure(
            text=f"You are exploring the {location}."
        )


    def search():
        event_message.configure(
            text="You search your surroundings carefully...\nYou might discover something interesting."
        )
        announcements.configure(
            text=f"You searched the {location}."
        )

    def fight():
        event_message.configure(
            text="You prepare for battle...\nAn enemy approaches!"
        )
        announcements.configure(
            text="Prepare for combat!"
        )

    # Button styling
    button_style = {
        "font": ("Georgia", 13, "bold"),
        "bg": "#252B38",
        "fg": "#E8C56A",
        "activebackground": "#3B4658",
        "activeforeground": "white",
        "width": 20,
        "pady": 10,
        "cursor": "hand2"
    }

    tk.Button(
        location_screen,
        text="Explore",
        command=explore,
        **button_style
    ).pack(pady=8)

    tk.Button(
        location_screen,
        text="Search Area",
        command=search,
        **button_style
    ).pack(pady=8)

    tk.Button(
        location_screen,
        text="Fight",
        command=fight,
        **button_style
    ).pack(pady=8)

    tk.Button(
        location_screen,
        text="Return to World Map",
        command=return_to_map,
        **button_style
    ).pack(pady=25)


# Return to world map
def return_to_map():
    global location_screen

    if location_screen:
        location_screen.destroy()
        location_screen = None

    map_title.configure(text="WORLD MAP")
    map_label.pack(fill="both", expand=True, padx=5, pady=5)

    announcements.configure(
        text="You returned to the world map."
    )


# Travel confirmation
def travel_to(location):
    global current_location

    answer = messagebox.askyesno(
        f"Travel to {location}?",
        f"{locations[location]}\n\nWould you like to travel here?"
    )

    if answer:
        current_location = location
        announcements.configure(
            text=f"You traveled to the {location}!"
        )
        show_location(location)


# Load world map
map_path = os.path.join(BASE_DIR, "assets", "world_map.png")
original_map = Image.open(map_path)

map_label = tk.Label(map_frame, bg="#344638")

# Location button positions
location_buttons = {
    "Forest": (0.25, 0.30),
    "Village": (0.50, 0.55),
    "Castle": (0.75, 0.25),
    "Cave": (0.70, 0.75)
}

for location, position in location_buttons.items():
    button = tk.Button(
        map_label,
        text=location,
        command=lambda name=location: travel_to(name),
        bg="#252B38",
        fg="#E8C56A",
        font=("Georgia", 10, "bold"),
        relief="raised",
        cursor="hand2"
    )

    button.place(
        relx=position[0],
        rely=position[1],
        anchor="center"
    )

map_label.pack(fill="both", expand=True, padx=5, pady=5)


# Resize map image
def resize_map(event):
    global map_photo

    width = event.width
    height = event.height

    if width <= 0 or height <= 0:
        return

    resized = original_map.resize(
        (width, height),
        Image.Resampling.LANCZOS
    )

    map_photo = ImageTk.PhotoImage(resized)
    map_label.configure(image=map_photo)


map_label.bind("<Configure>", resize_map)

# Run game
root.mainloop()
