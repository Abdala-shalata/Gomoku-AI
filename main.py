import tkinter as tk

from gui.board import GomokuGUI
from gui.settings import SettingsGUI

root = None


def start_game(board_size, difficulty, use_alpha_beta, heuristic_id):
    """Start the game with the selected settings."""
    global root

    for widget in root.winfo_children():
        widget.destroy()

    GomokuGUI(root, board_size, difficulty, use_alpha_beta, heuristic_id)

    algo_name = "AlphaBeta" if use_alpha_beta else "Minimax"
    root.title("Gomoku AI - %dx%d | %s | H%d" % (board_size, board_size, algo_name, heuristic_id))


def show_settings():
    """Show the settings window."""
    global root
    for widget in root.winfo_children():
        widget.destroy()
    SettingsGUI(root, start_game)


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Gomoku AI")

    # Center the window (the board sizes the window once the game starts)
    root.update_idletasks()
    window_width = 800
    window_height = 600
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width // 2) - (window_width // 2)
    y = (screen_height // 2) - (window_height // 2)
    root.geometry('%dx%d+%d+%d' % (window_width, window_height, x, y))

    SettingsGUI(root, start_game)
    root.mainloop()
