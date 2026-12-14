import random
import tkinter as tk
from pathlib import Path
from tkinter import messagebox

try:
    from PIL import Image, ImageTk
except ImportError:
    Image = None
    ImageTk = None

BASE_DIR = Path(__file__).resolve().parent

BG = "#171C27"
PANEL = "#252B38"
MAP_BG = "#344638"
GOLD = "#E8C56A"
TEXT = "#F0E5C8"
MUTED = "#B9C0C9"
BUTTON = "#30394A"
BUTTON_ACTIVE = "#46546A"
FONT = "Georgia"

armour_types = {
    "common": {"name": "Common Armour", "reduction": 0.05, "chance": 39.68},
    "uncommon": {"name": "Uncommon Armour", "reduction": 0.07, "chance": 31.75},
    "rare": {"name": "Rare Armour", "reduction": 0.10, "chance": 15.87},
    "epic": {"name": "Epic Armour", "reduction": 0.15, "chance": 7.94},
    "legendary": {"name": "Legendary Armour", "reduction": 0.20, "chance": 3.97},
    "mythic": {"name": "Mythic Armour", "reduction": 0.30, "chance": 0.79},
}

enemies = {
    "soldier": {"name": "Enemy Soldier", "health": 25, "armour": 5, "attack": 10, "gold_reward": 8},
    "goblin": {"name": "Goblin", "health": 15, "armour": 2, "attack": 7, "gold_reward": 5},
    "skeleton": {"name": "Skeleton", "health": 30, "armour": 8, "attack": 9, "gold_reward": 12},
    "spider": {"name": "Giant Spider", "health": 18, "armour": 1, "attack": 8, "gold_reward": 6},
    "witch": {"name": "Forest Witch", "health": 22, "armour": 3, "attack": 12, "gold_reward": 15},
    "wolf": {"name": "Dire Wolf", "health": 20, "armour": 2, "attack": 11, "gold_reward": 7},
}

required_locations = [
    "village", "forest", "castle", "cave", "swamp", "mountains",
    "temple", "mine", "graveyard", "frozen_lake", "caverns",
    "fields", "woods", "ruins"
]

locations = {
    "village": {
        "name": "The Village",
        "description": "A quiet village on the edge of a dark forest. Smoke rises from chimneys.",
        "exits": ["forest", "castle", "swamp"],
        "enemies": [], "explored": False, "map": (0.50, 0.53)
    },
    "forest": {
        "name": "The Dark Forest",
        "description": "Trees block out the sunlight. You hear something moving nearby.",
        "exits": ["village", "cave", "mountains", "woods"],
        "enemies": ["soldier", "spider", "witch", "wolf"], "explored": False, "map": (0.27, 0.29)
    },
    "castle": {
        "name": "The Lost Castle",
        "description": "An ancient castle stands before you. Its gates hang open.",
        "exits": ["village", "temple"],
        "enemies": ["skeleton", "soldier"], "explored": False, "map": (0.76, 0.24)
    },
    "cave": {
        "name": "The Hidden Cave",
        "description": "A dark cave filled with secrets and danger. Water drips from the ceiling.",
        "exits": ["forest", "mine", "caverns"],
        "enemies": ["goblin", "spider"], "explored": False, "map": (0.15, 0.63)
    },
    "swamp": {
        "name": "The Murky Swamp",
        "description": "Thick fog hangs over the muddy water. Something bubbles beneath the surface.",
        "exits": ["village", "graveyard", "ruins"],
        "enemies": ["witch", "spider", "wolf"], "explored": False, "map": (0.73, 0.72)
    },
    "mountains": {
        "name": "The Rocky Mountains",
        "description": "Sharp cliffs and cold wind. The path is steep and dangerous.",
        "exits": ["forest", "frozen_lake", "fields"],
        "enemies": ["soldier", "wolf"], "explored": False, "map": (0.43, 0.12)
    },
    "temple": {
        "name": "The Ruined Temple",
        "description": "Crumbling stone pillars and faded carvings. An eerie silence fills the air.",
        "exits": ["castle"],
        "enemies": ["skeleton", "witch"], "explored": False, "map": (0.91, 0.39)
    },
    "mine": {
        "name": "The Abandoned Mine",
        "description": "Old wooden supports creak under the weight of the mountain. Tracks lead deeper in.",
        "exits": ["cave"],
        "enemies": ["goblin", "skeleton"], "explored": False, "map": (0.08, 0.82)
    },
    "graveyard": {
        "name": "The Haunted Graveyard",
        "description": "Crooked tombstones and dead trees. A cold chill runs down your spine.",
        "exits": ["swamp"],
        "enemies": ["skeleton", "witch"], "explored": False, "map": (0.88, 0.83)
    },
    "frozen_lake": {
        "name": "The Frozen Lake",
        "description": "A vast sheet of ice stretches out before you. The wind howls across the surface.",
        "exits": ["mountains"],
        "enemies": ["wolf", "soldier"], "explored": False, "map": (0.57, 0.06)
    },
    "caverns": {
        "name": "The Crystal Caverns",
        "description": "Massive glowing crystals light up the dark tunnels. The air feels heavy with magic.",
        "exits": ["cave"],
        "enemies": ["spider", "skeleton"], "explored": False, "map": (0.07, 0.48)
    },
    "fields": {
        "name": "The Ashen Fields",
        "description": "Burnt earth and drifting ash. The ground still feels warm under your feet.",
        "exits": ["mountains"],
        "enemies": ["soldier", "wolf"], "explored": False, "map": (0.48, 0.84)
    },
    "woods": {
        "name": "The Whispering Woods",
        "description": "The trees seem to whisper secrets. Shadows move even when nothing is there.",
        "exits": ["forest"],
        "enemies": ["witch", "wolf", "spider"], "explored": False, "map": (0.17, 0.16)
    },
    "ruins": {
        "name": "The Sunken Ruins",
        "description": "Half-flooded stone buildings rise from the murky water. Ancient and forgotten.",
        "exits": ["swamp"],
        "enemies": ["goblin", "skeleton"], "explored": False, "map": (0.91, 0.61)
    },
    "guardian_gate": {
        "name": "The Guardian Gate",
        "description": "A massive fortified gate guarded by powerful warriors. This is the final barrier.",
        "exits": ["village"],
        "enemies": ["soldier", "skeleton"], "explored": False,
        "locked": True, "map": (0.61, 0.37)
    },
    "abyssal_throne": {
        "name": "The Abyssal Throne",
        "description": "A dark throne room deep underground. The final boss awaits...",
        "exits": ["guardian_gate"],
        "enemies": ["witch", "skeleton"], "explored": False,
        "locked": True, "map": (0.40, 0.69)
    },
}

class UnchartedGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Uncharted")
        self.root.configure(bg=BG)
        self.root.attributes("-fullscreen", True)
        self.root.bind("<Escape>", lambda event: self.root.attributes("-fullscreen", False))
        self.root.bind("<F11>", lambda event: self.root.attributes("-fullscreen", not self.root.attributes("-fullscreen")))

        self.player_name = "Adventurer"
        self.player_health = 100
        self.player_attack_damage = 15
        self.player_gold = 20
        self.player_armour = None
        self.player_potions = 0
        self.current_location = "village"
        self.boss_defeated = False
        self.in_combat = False
        self.combat_enemy = None
        self.combat_health = 0
        self.boss_phase = 1
        self.boss_attack = 16
        self.boss_name = "The Abyssal Lord"
        self.game_over = False
        self.combat_after = None
        self.map_photo = None
        self.map_image = None

        self.build_layout()
        self.show_map()
        self.update_stats()
        self.set_announcement("Welcome to Uncharted! Your adventure begins in the Village.")

    def build_layout(self):
        self.main = tk.Frame(self.root, bg=BG)
        self.main.pack(fill="both", expand=True, padx=12, pady=12)

        self.sidebar = tk.Frame(self.main, bg=PANEL, width=285)
        self.sidebar.pack(side="right", fill="y", padx=(8, 0))
        self.sidebar.pack_propagate(False)

        tk.Label(self.sidebar, text="UNCHARTED", font=(FONT, 20, "bold"),
                 fg=GOLD, bg=PANEL).pack(pady=(22, 18))

        tk.Label(self.sidebar, text="PLAYER STATS", font=(FONT, 14, "bold"),
                 fg=GOLD, bg=PANEL).pack(pady=(4, 8))
        self.stats_label = tk.Label(self.sidebar, text="", font=(FONT, 11),
                                    fg="white", bg=PANEL, justify="left", anchor="w")
        self.stats_label.pack(fill="x", padx=24, pady=4)

        tk.Label(self.sidebar, text="ANNOUNCEMENTS", font=(FONT, 14, "bold"),
                 fg=GOLD, bg=PANEL).pack(pady=(25, 8))
        self.announcement_label = tk.Label(
            self.sidebar, text="", font=(FONT, 10), fg=TEXT, bg=PANEL,
            wraplength=235, justify="left", anchor="nw"
        )
        self.announcement_label.pack(fill="x", padx=22, pady=5)

        tk.Label(self.sidebar, text="CONTROLS", font=(FONT, 12, "bold"),
                 fg=GOLD, bg=PANEL).pack(side="bottom", pady=(8, 4))
        tk.Label(self.sidebar, text="ESC: Exit fullscreen\nF11: Toggle fullscreen",
                 font=(FONT, 9), fg=MUTED, bg=PANEL, justify="center").pack(side="bottom", pady=(0, 18))

        self.content = tk.Frame(self.main, bg=MAP_BG)
        self.content.pack(side="left", fill="both", expand=True)

        self.header = tk.Label(self.content, text="WORLD MAP", font=(FONT, 20, "bold"),
                               fg=GOLD, bg=MAP_BG)
        self.header.pack(pady=12)

        self.screen = tk.Frame(self.content, bg=MAP_BG)
        self.screen.pack(fill="both", expand=True, padx=12, pady=(0, 12))

    def update_stats(self):
        if self.player_armour is None:
            armour_text = "None"
        else:
            armour = armour_types[self.player_armour]
            armour_text = f"{armour['name']} ({int(armour['reduction'] * 100)}%)"

        self.stats_label.configure(
            text=(
                f"Name: {self.player_name}\n"
                f"Health: {max(0, self.player_health)}/100\n"
                f"Attack: {self.player_attack_damage}\n"
                f"Gold: {self.player_gold}\n"
                f"Armour: {armour_text}\n"
                f"Potions: {self.player_potions}"
            )
        )

    def set_announcement(self, message):
        self.announcement_label.configure(text=message)

    def clear_screen(self):
        for widget in self.screen.winfo_children():
            widget.destroy()

    def make_button(self, parent, text, command, width=23):
        return tk.Button(
            parent, text=text, command=command,
            font=(FONT, 11, "bold"), bg=BUTTON, fg=GOLD,
            activebackground=BUTTON_ACTIVE, activeforeground="white",
            relief="raised", bd=2, cursor="hand2", width=width,
            padx=8, pady=7, wraplength=260
        )

    def show_map(self):
        if self.game_over:
            return
        self.in_combat = False
        self.clear_screen()
        self.header.configure(text="WORLD MAP")

        map_path = BASE_DIR / "assets" / "world_map.png"
        if Image is not None and map_path.exists():
            try:
                self.map_image = Image.open(map_path)
                self.map_label = tk.Label(self.screen, bg=MAP_BG)
                self.map_label.pack(fill="both", expand=True)
                self.map_label.bind("<Configure>", self.resize_map)
                self.map_label.after(50, self.resize_map)
                self.map_button_parent = self.map_label
                self.map_mode = "image"
            except Exception:
                self.draw_fallback_map()
        else:
            self.draw_fallback_map()

        self.add_map_buttons()
        self.set_announcement("Choose a location to travel to. You can only travel along connected paths.")

    def draw_fallback_map(self):
        self.map_mode = "canvas"
        self.map_canvas = tk.Canvas(self.screen, bg="#53664B", highlightthickness=0)
        self.map_canvas.pack(fill="both", expand=True)
        self.map_canvas.create_rectangle(0, 0, 2000, 2000, fill="#53664B", outline="")
        for x, y, rx, ry, color in [
            (180, 130, 170, 100, "#667A53"), (520, 390, 220, 150, "#455D43"),
            (850, 150, 190, 115, "#71815A"), (900, 600, 240, 140, "#465D4B"),
            (280, 650, 180, 110, "#64734E")
        ]:
            self.map_canvas.create_oval(x-rx, y-ry, x+rx, y+ry, fill=color, outline="")
        self.map_button_parent = self.map_canvas

    def resize_map(self, event=None):
        if self.map_image is None:
            return
        width = max(1, self.map_label.winfo_width())
        height = max(1, self.map_label.winfo_height())
        resized = self.map_image.resize((width, height), Image.Resampling.LANCZOS)
        self.map_photo = ImageTk.PhotoImage(resized)
        self.map_label.configure(image=self.map_photo)

    def add_map_buttons(self):
        for key, data in locations.items():
            x, y = data["map"]
            locked = data.get("locked", False)
            explored = data["explored"]
            if locked:
                label = data["name"] + " [LOCKED]"
            elif explored:
                label = data["name"].replace("The ", "") + " ✓"
            else:
                label = data["name"].replace("The ", "")

            btn = tk.Button(
                self.map_button_parent, text=label,
                command=lambda k=key: self.try_travel(k),
                font=(FONT, 8, "bold"), bg="#252B38",
                fg="#8E9299" if locked else GOLD,
                activebackground=BUTTON_ACTIVE, activeforeground="white",
                relief="raised", bd=2, cursor="hand2", padx=3, pady=3
            )
            if self.map_mode == "image":
                btn.place(relx=x, rely=y, anchor="center")
            else:
                self.map_canvas.update_idletasks()
                canvas_width = max(1, self.map_canvas.winfo_width())
                canvas_height = max(1, self.map_canvas.winfo_height())
                btn.place(x=int(x * canvas_width), y=int(y * canvas_height), anchor="center")

    def try_travel(self, destination):
        if self.game_over or self.in_combat:
            return
        data = locations[destination]
        if data.get("locked", False):
            messagebox.showinfo("Locked Location", "This path is still locked.")
            return
        current_exits = locations[self.current_location]["exits"]
        if destination not in current_exits:
            messagebox.showinfo("No Connected Path", "You cannot travel directly there. Look for a connected path from your current location.")
            return

        self.current_location = destination
        if destination == "abyssal_throne" and self.boss_defeated == False:
            self.start_boss_fight()
            return
        self.show_location()
        if locations[destination]["enemies"] and random.random() < 0.45:
            self.root.after(350, lambda: self.start_combat(random.choice(locations[destination]["enemies"])))

    def show_location(self):
        if self.game_over:
            return
        self.in_combat = False
        self.clear_screen()
        data = locations[self.current_location]
        self.header.configure(text=data["name"].upper())

        tk.Label(self.screen, text=data["name"].upper(), font=(FONT, 25, "bold"),
                 fg=GOLD, bg=MAP_BG).pack(pady=(18, 10))
        tk.Label(self.screen, text=data["description"], font=(FONT, 12),
                 fg="white", bg=MAP_BG, wraplength=760, justify="center").pack(pady=8)

        if data["explored"]:
            status = "ALREADY EXPLORED — you have found everything of value here."
        else:
            status = "Unexplored — search this area for supplies and discoveries."
        tk.Label(self.screen, text=status, font=(FONT, 10, "italic"),
                 fg=TEXT, bg=MAP_BG, wraplength=760).pack(pady=8)

        action_frame = tk.Frame(self.screen, bg=MAP_BG)
        action_frame.pack(pady=12)
        if not data["explored"]:
            self.make_button(action_frame, "Explore Area", self.explore_area, 24).pack(pady=6)
        else:
            tk.Label(
                action_frame,
                text="✓ AREA EXPLORED",
                font=(FONT, 12, "bold"),
                fg=GOLD,
                bg=MAP_BG
            ).pack(pady=6)

        tk.Label(self.screen, text="AVAILABLE PATHS", font=(FONT, 13, "bold"),
                 fg=GOLD, bg=MAP_BG).pack(pady=(12, 6))

        paths_frame = tk.Frame(self.screen, bg=MAP_BG)
        paths_frame.pack(pady=4)

        for exit_key in data["exits"]:
            exit_data = locations[exit_key]
            locked = exit_data.get("locked", False)
            explored = exit_data["explored"]
            text = exit_data["name"]
            if locked:
                text += "  [LOCKED]"
            elif explored:
                text += "  ✓"
            btn = self.make_button(
                paths_frame, text,
                lambda k=exit_key: self.try_travel(k), 30
            )
            btn.pack(pady=3)
            if locked:
                btn.configure(state="disabled", fg="#8E9299")

        bottom = tk.Frame(self.screen, bg=MAP_BG)
        bottom.pack(side="bottom", pady=12)
        self.make_button(bottom, "Return to World Map", self.show_map, 22).pack()

    def explore_area(self):
        if self.game_over:
            return
        data = locations[self.current_location]
        if data.get("locked", False):
            self.set_announcement("This area is still locked.")
            return
        if data["explored"]:
            self.set_announcement("You have already searched this area thoroughly.")
            return

        self.set_announcement(f"You begin exploring {data['name']}...")
        self.make_exploration_result()

    def make_exploration_result(self):
        data = locations[self.current_location]
        if random.random() < 0.50:
            enemy_key = random.choice(data["enemies"] or ["soldier", "goblin", "spider", "wolf", "witch"])
            self.start_combat(enemy_key, after_combat="exploration")
        else:
            self.grant_exploration_rewards()

    def grant_exploration_rewards(self):
        gold_found = random.randint(5, 15)
        potions_found = random.randint(1, 3)
        self.player_gold += gold_found
        self.player_potions += potions_found
        messages = [f"You found {gold_found} gold!", f"You found {potions_found} potion(s)!"]

        if random.random() < 0.45:
            armour_message = self.find_armour()
            messages.append(armour_message)

        locations[self.current_location]["explored"] = True
        self.check_unlocks()
        self.update_stats()
        self.show_location()
        self.set_announcement(" ".join(messages) + " This area has been fully explored.")

    def find_armour(self):
        roll = random.uniform(0, 100)
        cumulative = 0
        chosen = "mythic"
        for key, armour in armour_types.items():
            cumulative += armour["chance"]
            if roll < cumulative:
                chosen = key
                break

        new_armour = armour_types[chosen]
        percent = int(new_armour["reduction"] * 100)
        message = f"Found {new_armour['name']} ({percent}% damage reduction)."
        if self.player_armour is None or new_armour["reduction"] > armour_types[self.player_armour]["reduction"]:
            self.player_armour = chosen
            message += " Better armour equipped!"
        else:
            message += " Your current armour is better, so you kept it."
        return message

    def check_unlocks(self):
        all_normal_explored = True
        for key in required_locations:
            if locations[key]["explored"] == False:
                all_normal_explored = False
        if all_normal_explored and locations["guardian_gate"]["locked"]:
            locations["guardian_gate"]["locked"] = False
            if "guardian_gate" not in locations["village"]["exits"]:
                locations["village"]["exits"].append("guardian_gate")
            self.set_announcement("THE GUARDIAN GATE HAS BEEN UNLOCKED! A new path has opened in the Village.")
        if locations["guardian_gate"]["explored"] and locations["abyssal_throne"]["locked"]:
            locations["abyssal_throne"]["locked"] = False
            if "abyssal_throne" not in locations["guardian_gate"]["exits"]:
                locations["guardian_gate"]["exits"].append("abyssal_throne")
            self.set_announcement("THE ABYSSAL THRONE HAS BEEN UNLOCKED! The final path is now open...")

    def start_combat(self, enemy_key, after_combat=None):
        if self.game_over:
            return
        self.in_combat = True
        self.combat_enemy = enemy_key
        self.combat_health = enemies[enemy_key]["health"]
        self.combat_after = after_combat
        self.show_combat_screen()

    def show_combat_screen(self, message=None):
        self.clear_screen()
        enemy = enemies[self.combat_enemy]
        self.header.configure(text="COMBAT")
        tk.Label(self.screen, text=f"A {enemy['name']} appears!", font=(FONT, 23, "bold"),
                 fg=GOLD, bg=MAP_BG).pack(pady=(28, 12))
        self.combat_info = tk.Label(
            self.screen,
            text=f"Enemy Health: {max(0, self.combat_health)}\nYour Health: {max(0, self.player_health)}",
            font=(FONT, 14), fg="white", bg=MAP_BG, justify="center"
        )
        self.combat_info.pack(pady=12)
        self.combat_message = tk.Label(
            self.screen, text=message or "What would you like to do?",
            font=(FONT, 11), fg=TEXT, bg=MAP_BG, wraplength=700, justify="center"
        )
        self.combat_message.pack(pady=15)

        buttons = tk.Frame(self.screen, bg=MAP_BG)
        buttons.pack(pady=12)
        self.make_button(buttons, "Attack", self.player_attack, 22).pack(pady=6)
        potion_btn = self.make_button(buttons, f"Use Potion ({self.player_potions})", self.use_potion, 22)
        potion_btn.pack(pady=6)
        self.make_button(buttons, "Run", self.run_from_combat, 22).pack(pady=6)

    def refresh_combat_info(self, message):
        self.update_stats()
        self.show_combat_screen(message)

    def player_attack(self):
        if not self.in_combat or self.game_over:
            return
        enemy = enemies[self.combat_enemy]
        damage = max(1, self.player_attack_damage - enemy["armour"])
        self.combat_health -= damage
        if self.combat_health <= 0:
            self.finish_combat_victory()
            return
        enemy_damage = self.apply_armour(enemy["attack"])
        self.player_health -= enemy_damage
        if self.player_health <= 0:
            self.end_game(False)
            return
        self.refresh_combat_info(
            f"You dealt {damage} damage. {enemy['name']} responded. You lost {enemy_damage} health."
        )

    def apply_armour(self, base_damage):
        if self.player_armour is None:
            return base_damage
        reduction = armour_types[self.player_armour]["reduction"]
        return max(1, int(base_damage * (1 - reduction)))

    def use_potion(self):
        if not self.in_combat or self.game_over:
            return
        if self.player_potions <= 0:
            self.combat_message.configure(text="You don't have any potions!")
            return
        self.player_potions -= 1
        old_health = self.player_health
        self.player_health = min(100, self.player_health + 20)
        healed = self.player_health - old_health
        enemy = enemies[self.combat_enemy]
        enemy_damage = self.apply_armour(enemy["attack"])
        self.player_health -= enemy_damage
        if self.player_health <= 0:
            self.end_game(False)
            return
        self.refresh_combat_info(f"You used a potion and restored {healed} health. The enemy hit you for {enemy_damage}.")

    def run_from_combat(self):
        if not self.in_combat or self.game_over:
            return
        self.player_health //= 2
        self.in_combat = False
        self.update_stats()
        if self.player_health <= 0:
            self.end_game(False)
            return
        self.show_location()
        self.set_announcement("You escaped, but lost half of your remaining health.")

    def finish_combat_victory(self):
        enemy = enemies[self.combat_enemy]
        reward = enemy["gold_reward"]
        self.player_gold += reward
        self.in_combat = False
        self.update_stats()
        after = self.combat_after
        if after == "exploration":
            self.grant_exploration_rewards()
        else:
            self.show_location()
            self.set_announcement(f"You defeated the {enemy['name']} and gained {reward} gold!")

    def start_boss_fight(self):
        self.in_combat = True
        self.combat_enemy = None
        self.boss_health = 90
        self.boss_phase = 1
        self.boss_attack = 16
        self.show_boss_screen()

    def show_boss_screen(self, message="The Abyssal Lord stands before you."):
        self.clear_screen()
        self.header.configure(text="FINAL BOSS")
        tk.Label(self.screen, text="THE ABYSSAL LORD", font=(FONT, 25, "bold"),
                 fg=GOLD, bg=MAP_BG).pack(pady=(25, 12))
        tk.Label(self.screen, text=f"Phase {self.boss_phase}     Boss Health: {max(0, self.boss_health)}",
                 font=(FONT, 14), fg="white", bg=MAP_BG).pack(pady=8)
        tk.Label(self.screen, text=f"Your Health: {max(0, self.player_health)}",
                 font=(FONT, 13), fg="white", bg=MAP_BG).pack(pady=5)
        tk.Label(self.screen, text=message, font=(FONT, 11), fg=TEXT, bg=MAP_BG,
                 wraplength=700, justify="center").pack(pady=15)
        buttons = tk.Frame(self.screen, bg=MAP_BG)
        buttons.pack(pady=12)
        self.make_button(buttons, "Attack", self.boss_player_attack, 22).pack(pady=6)
        self.make_button(buttons, f"Use Potion ({self.player_potions})", self.boss_use_potion, 22).pack(pady=6)
        self.make_button(buttons, "Run (blocked)", lambda: self.show_boss_screen("The Abyssal Lord blocks your path. You cannot escape."), 22).pack(pady=6)

    def boss_player_attack(self):
        if not self.in_combat or self.game_over:
            return
        damage = max(1, self.player_attack_damage)
        self.boss_health -= damage
        if self.boss_phase == 1 and self.boss_health <= 40:
            self.boss_phase = 2
            self.boss_health = 70
            self.boss_attack = 26
            self.boss_enemy_turn("The Abyssal Lord enters Phase 2, restores its strength, and becomes more aggressive!")
            return
        if self.boss_health <= 0:
            self.finish_boss_victory()
            return
        self.boss_enemy_turn(f"You hit the Abyssal Lord for {damage} damage.")

    def boss_enemy_turn(self, message):
        damage = self.apply_armour(self.boss_attack)
        self.player_health -= damage
        if self.player_health <= 0:
            self.end_game(False)
            return
        self.update_stats()
        self.show_boss_screen(f"{message}\nThe Abyssal Lord dealt {damage} damage.")

    def boss_use_potion(self):
        if not self.in_combat or self.game_over:
            return
        if self.player_potions <= 0:
            self.show_boss_screen("You don't have any potions!")
            return
        self.player_potions -= 1
        old_health = self.player_health
        self.player_health = min(100, self.player_health + 20)
        healed = self.player_health - old_health
        self.boss_enemy_turn(f"You restored {healed} health with a potion.")

    def finish_boss_victory(self):
        self.in_combat = False
        self.boss_defeated = True
        self.player_gold += 100
        self.update_stats()
        self.clear_screen()
        self.header.configure(text="VICTORY")
        tk.Label(self.screen, text="THE ABYSSAL LORD HAS FALLEN", font=(FONT, 25, "bold"),
                 fg=GOLD, bg=MAP_BG).pack(pady=(70, 20))
        tk.Label(self.screen, text="You gained 100 gold!\nCongratulations... you have beaten the game!",
                 font=(FONT, 14), fg="white", bg=MAP_BG, justify="center").pack(pady=15)
        self.set_announcement("Victory! You defeated the Abyssal Lord and completed Uncharted.")
        self.make_button(self.screen, "Return to World Map", self.show_map, 24).pack(pady=25)

    def end_game(self, victory):
        self.game_over = True
        self.in_combat = False
        self.update_stats()
        self.clear_screen()
        self.header.configure(text="GAME OVER")
        tk.Label(self.screen, text="GAME OVER", font=(FONT, 30, "bold"),
                 fg=GOLD, bg=MAP_BG).pack(pady=(90, 20))
        tk.Label(self.screen, text="Your adventure has come to an end.",
                 font=(FONT, 14), fg="white", bg=MAP_BG).pack(pady=10)
        self.set_announcement("You have been defeated.")
        self.make_button(self.screen, "Quit Game", self.root.destroy, 22).pack(pady=25)

def main():
    root = tk.Tk()
    game = UnchartedGame(root)

    def ask_name():
        dialog = tk.Toplevel(root)
        dialog.title("Welcome to Uncharted")
        dialog.configure(bg=PANEL)
        dialog.resizable(False, False)
        dialog.transient(root)
        dialog.grab_set()
        dialog.geometry("380x190")
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() - 380) // 2
        y = (dialog.winfo_screenheight() - 190) // 2
        dialog.geometry(f"+{x}+{y}")

        tk.Label(dialog, text="Welcome to Uncharted!", font=(FONT, 16, "bold"),
                 fg=GOLD, bg=PANEL).pack(pady=(22, 8))
        tk.Label(dialog, text="Enter your name:", font=(FONT, 11),
                 fg="white", bg=PANEL).pack(pady=4)
        entry = tk.Entry(dialog, font=(FONT, 12), justify="center")
        entry.pack(pady=6)
        entry.insert(0, "Adventurer")

        def submit():
            name = entry.get().strip()
            game.player_name = name if name else "Adventurer"
            game.update_stats()
            game.set_announcement(f"Welcome, {game.player_name}! Your adventure begins in the Village.")
            dialog.destroy()

        tk.Button(dialog, text="Begin Adventure", command=submit, font=(FONT, 10, "bold"),
                  bg=BUTTON, fg=GOLD, activebackground=BUTTON_ACTIVE,
                  activeforeground="white", padx=12, pady=5).pack(pady=10)
        entry.bind("<Return>", lambda event: submit())
        entry.focus_set()

    root.after(150, ask_name)
    root.mainloop()

if __name__ == "__main__":
    main()