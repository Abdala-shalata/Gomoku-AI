import threading
import tkinter as tk
from tkinter import messagebox

import ai
import game_rules


class GomokuGUI:
    def __init__(self, root, board_size=15, difficulty=2, use_alpha_beta=True, heuristic_id=1):
        self.root = root

        # --- Game Settings ---
        self.BOARD_SIZE = board_size
        self.difficulty = difficulty
        self.use_alpha_beta = use_alpha_beta
        self.heuristic_id = heuristic_id

        # Responsive cell size so 15x15, 17x17 and 19x19 all fit on screen
        self.CELL_SIZE = max(18, min(40, 660 // (self.BOARD_SIZE + 1)))
        self.OFFSET = self.CELL_SIZE
        self.board_pixels = self.CELL_SIZE * (self.BOARD_SIZE - 1) + 2 * self.OFFSET

        self.ai_player = 'x'
        self.human_player = 'o'
        self.game_over = False
        self.thinking = False

        # --- UI LAYOUT ---
        self.info_frame = tk.Frame(root, bg="#E3C188")
        self.info_frame.pack(fill="x", pady=5)

        algo_text = "Alpha-Beta" if use_alpha_beta else "Minimax"
        self.config_label = tk.Label(
            self.info_frame,
            text="Mode: %s | Depth: %d | H%d | Board: %dx%d"
                 % (algo_text, difficulty, heuristic_id, board_size, board_size),
            font=("Arial", 10, "bold"), bg="#E3C188", fg="#333")
        self.config_label.pack()

        self.canvas = tk.Canvas(root, width=self.board_pixels, height=self.board_pixels, bg="#E3C188")
        self.canvas.pack()
        self.canvas.bind("<Button-1>", self.handle_click)

        self.stats_frame = tk.Frame(root, bg="#333", pady=5)
        self.stats_frame.pack(fill="x")

        self.time_label = tk.Label(
            self.stats_frame, text="Waiting for first move...",
            font=("Consolas", 12, "bold"), bg="#333", fg="#00FF00")
        self.time_label.pack()

        self.reset_game()

        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="New Game", command=self.reset_game,
                  font=("Arial", 12), padx=10).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Settings", command=self.open_settings,
                  font=("Arial", 12), padx=10).pack(side="left", padx=5)

        # Let the window size itself to fit whatever board was chosen
        self.root.update_idletasks()
        self.root.geometry("")

    def open_settings(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        try:
            from gui.settings import SettingsGUI
            import main
            SettingsGUI(self.root, main.start_game)
        except ImportError:
            print("Error loading settings menu")

    def reset_game(self):
        self.board = [['.' for _ in range(self.BOARD_SIZE)] for _ in range(self.BOARD_SIZE)]
        self.canvas.delete("all")
        self.draw_grid()
        self.game_over = False
        self.thinking = False
        if hasattr(self, 'time_label'):
            self.time_label.config(text="Ready to play!", fg="white")

    def draw_grid(self):
        for i in range(self.BOARD_SIZE):
            x = self.OFFSET + i * self.CELL_SIZE
            y = self.OFFSET + i * self.CELL_SIZE
            self.canvas.create_line(x, self.OFFSET, x, self.board_pixels - self.OFFSET)
            self.canvas.create_line(self.OFFSET, y, self.board_pixels - self.OFFSET, y)
            self.canvas.create_text(x, self.OFFSET - 12, text=str(i), font=("Arial", 7))
            self.canvas.create_text(self.OFFSET - 12, y, text=str(i), font=("Arial", 7))

        center_pos = (self.BOARD_SIZE - 1) // 2
        center = self.OFFSET + center_pos * self.CELL_SIZE
        self.canvas.create_oval(center - 3, center - 3, center + 3, center + 3, fill="black")

    def draw_piece(self, r, c, player):
        x = self.OFFSET + c * self.CELL_SIZE
        y = self.OFFSET + r * self.CELL_SIZE
        radius = int(self.CELL_SIZE * 0.38)
        color = "black" if player == self.ai_player else "white"
        outline = "white" if player == self.ai_player else "black"
        self.canvas.create_oval(x - radius, y - radius, x + radius, y + radius,
                                fill=color, outline=outline)

    def handle_click(self, event):
        if self.game_over or self.thinking:
            return

        c = round((event.x - self.OFFSET) / self.CELL_SIZE)
        r = round((event.y - self.OFFSET) / self.CELL_SIZE)

        if not (0 <= r < self.BOARD_SIZE and 0 <= c < self.BOARD_SIZE):
            return
        if self.board[r][c] != '.':
            return

        # --- Human Move ---
        self.board[r][c] = self.human_player
        self.draw_piece(r, c, self.human_player)
        if self.check_end(self.human_player):
            return

        # --- AI Move (runs in a background thread so the window stays responsive) ---
        self.thinking = True
        self.root.config(cursor="watch")
        self.time_label.config(text="AI is thinking...", fg="yellow")
        threading.Thread(target=self._ai_turn, daemon=True).start()

    def _ai_turn(self):
        move, duration, nodes = ai.best_move(
            self.board,
            max_depth=self.difficulty,
            ai=self.ai_player,
            human=self.human_player,
            use_alpha_beta=self.use_alpha_beta,
            heuristic_id=self.heuristic_id,
            verbose=False,
        )
        self.root.after(0, lambda: self._apply_ai_move(move, duration, nodes))

    def _apply_ai_move(self, move, duration, nodes):
        self.thinking = False
        self.root.config(cursor="")
        self.time_label.config(
            text="Last move: %.4f s | Nodes visited: %d" % (duration, nodes),
            fg="#00FF00")

        if move:
            r_ai, c_ai = move
            self.board[r_ai][c_ai] = self.ai_player
            self.draw_piece(r_ai, c_ai, self.ai_player)
            self.check_end(self.ai_player)

    def check_end(self, player):
        winner = game_rules.check_winner(self.board)
        if winner:
            self.game_over = True
            msg = "You Win!" if winner == self.human_player else "AI Wins!"
            if winner == 'tie':
                msg = "It's a Tie!"
            messagebox.showinfo("Game Over", msg)
            return True
        return False
