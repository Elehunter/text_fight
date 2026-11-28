"""
Combat UI mockup (tkinter) - layout only, no game logic.
Buttons just write to the history log so you can judge the look and feel.
"""
import tkinter as tk
from tkinter import ttk

BG = "#1e1e2e"
PANEL = "#2a2a3d"
FG = "#e6e6f0"
ACCENT = "#7aa2f7"
PLAYER_COLOR = "#4ade80"
ENEMY_COLOR = "#f87171"


class CombatUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Combat")
        self.configure(bg=BG)
        self.geometry("820x640")
        self.minsize(720, 560)

        self._setup_styles()

        # Placeholder stats (swap these for your real game values)
        self.player_max_hp, self.player_hp = 100, 100
        self.enemy_max_hp, self.enemy_hp = 120, 120

        self._build_arena()
        self._build_controls()
        self._build_log()

        self.log("A wild enemy appears!")

    # ---------- styling ----------
    def _setup_styles(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("Player.Horizontal.TProgressbar", troughcolor="#12121c",
                        background=PLAYER_COLOR, thickness=18, borderwidth=0)
        style.configure("Enemy.Horizontal.TProgressbar", troughcolor="#12121c",
                        background=ENEMY_COLOR, thickness=18, borderwidth=0)

    # ---------- top: fighters ----------
    def _build_arena(self):
        arena = tk.Frame(self, bg=BG)
        arena.pack(fill="x", padx=16, pady=(16, 8))
        arena.columnconfigure((0, 1, 2), weight=1, uniform="a")

        self.player_hp_label, self.player_bar = self._fighter_panel(
            arena, 0, "PLAYER", PLAYER_COLOR, "Player.Horizontal.TProgressbar",
            self.player_hp, self.player_max_hp)

        tk.Label(arena, text="VS", bg=BG, fg=FG,
                 font=("Helvetica", 22, "bold")).grid(row=0, column=1)

        self.enemy_hp_label, self.enemy_bar = self._fighter_panel(
            arena, 2, "ENEMY", ENEMY_COLOR, "Enemy.Horizontal.TProgressbar",
            self.enemy_hp, self.enemy_max_hp)

    def _fighter_panel(self, parent, col, name, color, bar_style, hp, max_hp):
        panel = tk.Frame(parent, bg=PANEL, padx=12, pady=12)
        panel.grid(row=0, column=col, sticky="nsew", padx=6)

        tk.Label(panel, text=name, bg=PANEL, fg=color,
                 font=("Helvetica", 13, "bold")).pack()

        # Sprite placeholder - replace with a PhotoImage or canvas drawing
        sprite = tk.Canvas(panel, width=140, height=140, bg="#12121c",
                           highlightthickness=0)
        sprite.pack(pady=10)
        sprite.create_rectangle(30, 30, 110, 110, outline=color, width=3)
        sprite.create_text(70, 70, text=name[0], fill=color,
                           font=("Helvetica", 36, "bold"))

        bar = ttk.Progressbar(panel, style=bar_style, maximum=max_hp,
                              value=hp, length=180)
        bar.pack(pady=(0, 4))

        hp_label = tk.Label(panel, text=f"{hp} / {max_hp} HP", bg=PANEL,
                            fg=FG, font=("Helvetica", 11))
        hp_label.pack()
        return hp_label, bar

    # ---------- middle: action buttons ----------
    def _build_controls(self):
        controls = tk.Frame(self, bg=BG)
        controls.pack(fill="x", padx=16, pady=8)
        controls.columnconfigure((0, 1), weight=1, uniform="c")

        # Dodge pad (D-pad layout)
        dodge = tk.LabelFrame(controls, text=" Dodge ", bg=PANEL, fg=FG,
                              font=("Helvetica", 11, "bold"), padx=10, pady=10,
                              labelanchor="n")
        dodge.grid(row=0, column=0, sticky="nsew", padx=6)
        for c in range(3):
            dodge.columnconfigure(c, weight=1)

        self._btn(dodge, "▲ Up", lambda: self.on_action("Dodge up")).grid(row=0, column=1, pady=2)
        self._btn(dodge, "◀ Left", lambda: self.on_action("Dodge left")).grid(row=1, column=0, pady=2)
        self._btn(dodge, "Right ▶", lambda: self.on_action("Dodge right")).grid(row=1, column=2, pady=2)
        self._btn(dodge, "▼ Down", lambda: self.on_action("Dodge down")).grid(row=2, column=1, pady=2)

        # Combat actions
        combat = tk.LabelFrame(controls, text=" Actions ", bg=PANEL, fg=FG,
                               font=("Helvetica", 11, "bold"), padx=10, pady=10,
                               labelanchor="n")
        combat.grid(row=0, column=1, sticky="nsew", padx=6)
        combat.columnconfigure(0, weight=1)

        self._btn(combat, "⚔  Attack", lambda: self.on_action("Attack"),
                  color="#f59e0b").grid(row=0, column=0, sticky="ew", pady=3)
        self._btn(combat, "🛡  Block", lambda: self.on_action("Block"),
                  color=ACCENT).grid(row=1, column=0, sticky="ew", pady=3)
        self._btn(combat, "✦  Parry", lambda: self.on_action("Parry"),
                  color="#c084fc").grid(row=2, column=0, sticky="ew", pady=3)

    def _btn(self, parent, text, command, color="#3b3b57"):
        b = tk.Button(parent, text=text, command=command, bg=color, fg="white",
                      activebackground=FG, activeforeground="#000",
                      relief="flat", bd=0, padx=14, pady=8, width=9,
                      font=("Helvetica", 11, "bold"), cursor="hand2")
        return b

    # ---------- bottom: history log ----------
    def _build_log(self):
        frame = tk.LabelFrame(self, text=" History ", bg=PANEL, fg=FG,
                              font=("Helvetica", 11, "bold"), padx=8, pady=8)
        frame.pack(fill="both", expand=True, padx=16, pady=(8, 16))

        self.log_box = tk.Text(frame, height=8, bg="#12121c", fg=FG,
                               insertbackground=FG, relief="flat",
                               font=("Consolas", 10), state="disabled",
                               wrap="word")
        scroll = ttk.Scrollbar(frame, command=self.log_box.yview)
        self.log_box.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right", fill="y")
        self.log_box.pack(side="left", fill="both", expand=True)

    # ---------- helpers ----------
    def log(self, message):
        self.log_box.configure(state="normal")
        self.log_box.insert("end", f"• {message}\n")
        self.log_box.see("end")
        self.log_box.configure(state="disabled")

    def set_health(self, who, hp):
        """Call this from your game code to update a health display."""
        if who == "player":
            self.player_hp = max(0, hp)
            self.player_bar["value"] = self.player_hp
            self.player_hp_label.config(text=f"{self.player_hp} / {self.player_max_hp} HP")
        else:
            self.enemy_hp = max(0, hp)
            self.enemy_bar["value"] = self.enemy_hp
            self.enemy_hp_label.config(text=f"{self.enemy_hp} / {self.enemy_max_hp} HP")

    def on_action(self, action):
        # Demo only: log the action, and nudge health on attack so you can see the bars move
        self.log(f"Player used: {action}")
        if action == "Attack":
            self.set_health("enemy", self.enemy_hp - 10)
            self.log("Enemy took 10 damage.")


if __name__ == "__main__":
    CombatUI().mainloop()
