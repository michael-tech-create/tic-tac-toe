""" tic toc toe game with gui in python"""
import tkinter as tk
from tkinter import font
from typing import NamedTuple
from itertools import cycle

class Player(NamedTuple):
    label: str
    color: str

class Move(NamedTuple):
    row: int
    col: int
    label: str = ""

class TicTacToeGame():
    def __init__(self, players=DEFAULT_PLAYERS, board_size=BOARD_SIZE):
        self._players = cycle(players)
        self.board_size = board_size
        self.current_player = next(self._players)
        self.winner_combo = []
        self._current_moves = []
        self._has_winner = False
        self._winning_combos = []
        self._setup_board()
    def _setup_board(self):
        self._current_moves = [
            [Move(row, col) for col in range(self.board_size)]
            for row in range(self.board_size)
        ]
        self._winning_combos = self._get_wining_combos()
    def _get_winning_combos(self):
        rows = [
            [(move.row, move.col) for move in row]
            for row in self._current_moves
        ]
        columns = [list(col) for col in zip(*rows)]
        first_diagonal = [row[i] for i, row in enumerate]

BOARD_SIZE = 3
DEFAULT_PLAYERS = (
    Player(label="X", color="white"),
    Player(label="O", color="red")
)
class TicTacToeBoard(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Tic-Tac-Toe")
        self.cells = {}
        self._create_board_display()
        self._create_board_grid()
    def _create_board_display(self):
        display_frame = tk.Frame(master=self)
        display_frame.pack(fill=tk.X)
        self.display = tk.Label(
            master=display_frame,
            text="Ready?",
            fg="white",
            font=font.Font(size=28, weight="bold"),
        )
        self.display.pack()
    def _create_board_grid(self):
        grid_frame = tk.Frame(master=self)
        grid_frame.pack()
        for row in range(3):
            self.rowconfigure(row, weight=1, minsize=50)
            self.columnconfigure(row, weight=1, minsize=75)
            for col in range(3):
                button = tk.Button(
                    master=grid_frame,
                    text="",
                    font=font.Font(family="Helvetica", size=36, weight="bold"),
                    fg="black",
                    bg="#2b2d42",
                    activebackground="#3d405b",
                    activeforeground="#edf2f4",
                    width=4,
                    relief="flat",
                    borderwidth=0,
                    height=2,
                    highlightbackground="black",
                    )
                self.cells[button] = (row, col)
                button.grid(
                    row=row,
                    column=col,
                    padx=4,
                    pady=4,
                    sticky="nsew"
                )
def main():
    board = TicTacToeBoard()
    board.mainloop()
if __name__ == "__main__":
    main()