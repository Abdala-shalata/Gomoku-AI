import tkinter as tk


class SettingsGUI:
    def __init__(self, root, start_game_callback):
        self.root = root
        self.start_game_callback = start_game_callback
        self.root.title("Gomoku Settings")

        main_frame = tk.Frame(root, bg="#E3C188", padx=40, pady=40)
        main_frame.pack(expand=True, fill="both")

        tk.Label(main_frame, text="Gomoku Game Settings",
                 font=("Arial", 20, "bold"), bg="#E3C188").pack(pady=(0, 20))

        # --- LEFT COLUMN: Game Rules ---
        left_frame = tk.Frame(main_frame, bg="#E3C188")
        left_frame.pack(side="left", fill="y", padx=10)

        size_frame = tk.LabelFrame(left_frame, text="Board Size",
                                   font=("Arial", 12, "bold"),
                                   bg="#E3C188", padx=20, pady=10)
        size_frame.pack(pady=10, fill="x")

        self.size_var = tk.IntVar(value=15)
        for size in [15, 17, 19]:
            tk.Radiobutton(size_frame, text="%d x %d" % (size, size),
                           variable=self.size_var, value=size,
                           bg="#E3C188", activebackground="#E3C188").pack(anchor="w")

        diff_frame = tk.LabelFrame(left_frame, text="Difficulty Level",
                                   font=("Arial", 12, "bold"),
                                   bg="#E3C188", padx=20, pady=10)
        diff_frame.pack(pady=10, fill="x")

        self.diff_var = tk.IntVar(value=2)

        difficulties = [
            ("Easy", 1),
            ("Medium", 2),
            ("Hard", 3),
            ("Expert", 4),
        ]
        for text, depth in difficulties:
            tk.Radiobutton(diff_frame, text=text,
                           variable=self.diff_var, value=depth,
                           bg="#E3C188", activebackground="#E3C188").pack(anchor="w")

        # --- RIGHT COLUMN: AI Experiments ---
        right_frame = tk.Frame(main_frame, bg="#E3C188")
        right_frame.pack(side="left", fill="y", padx=10)

        algo_frame = tk.LabelFrame(right_frame, text="Algorithm",
                                   font=("Arial", 12, "bold"),
                                   bg="#E3C188", padx=20, pady=10)
        algo_frame.pack(pady=10, fill="x")

        self.algo_var = tk.BooleanVar(value=True)
        tk.Radiobutton(algo_frame, text="Standard Minimax", variable=self.algo_var, value=False,
                       bg="#E3C188", activebackground="#E3C188").pack(anchor="w")
        tk.Radiobutton(algo_frame, text="Alpha-Beta Pruning", variable=self.algo_var, value=True,
                       bg="#E3C188", activebackground="#E3C188").pack(anchor="w")

        heur_frame = tk.LabelFrame(right_frame, text="Heuristic Function",
                                   font=("Arial", 12, "bold"),
                                   bg="#E3C188", padx=20, pady=10)
        heur_frame.pack(pady=10, fill="x")

        self.heur_var = tk.IntVar(value=1)
        tk.Radiobutton(heur_frame, text="Heuristic 1 (Sequence)", variable=self.heur_var, value=1,
                       bg="#E3C188", activebackground="#E3C188").pack(anchor="w")
        tk.Radiobutton(heur_frame, text="Heuristic 2 (Positional)", variable=self.heur_var, value=2,
                       bg="#E3C188", activebackground="#E3C188").pack(anchor="w")

        tk.Button(main_frame, text="Start Experiment", command=self.start_game,
                  font=("Arial", 14, "bold"), bg="#4CAF50", fg="white",
                  padx=30, pady=10, cursor="hand2").pack(side="bottom", pady=30)

    def start_game(self):
        self.start_game_callback(
            self.size_var.get(),
            self.diff_var.get(),
            self.algo_var.get(),
            self.heur_var.get(),
        )
