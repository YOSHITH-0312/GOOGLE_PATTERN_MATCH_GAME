"""Week 4: solve the puzzles my engine can handle and read the answer letter.

Number for a puzzle = (your score - opponent's score - 0.5).
Letter = that-numbered letter of the puzzle's own title (spaces and hyphens
removed). Run:  python solve_puzzles.py   (takes about a minute)
"""
import csv
import os
import chess
from go_chess import State, forced_mates, scores

HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    with open(os.path.join(HERE, "..", "data", "positions.csv")) as f:
        return {row["puzzle"]: row for row in csv.DictReader(f)}


def letter(title, number):
    squeezed = "".join(c for c in title if c.isalpha()).upper()
    return squeezed[int(number) - 1]


def solve(row, black_must_win=False):
    board = chess.Board(row["fen"])
    me_white = board.turn
    best = []
    for first, lines in forced_mates(State(board), int(row["moves"])):
        for line, final in lines:
            if len(line) != 2 * int(row["moves"]) - 1:
                continue                       # must mate on exactly move N
            white, black = scores(final)
            mine, theirs = (white, black) if me_white else (black, white)
            if black_must_win and not black > white:
                continue
            best.append((" ".join(line), mine - theirs - 0.5))
    return best


if __name__ == "__main__":
    data = load()
    rows = [("Example", False), ("Setting a trap", False),
            ("Fencing Mastery", True), ("Self-sacrifice", False)]
    for title, need_win in rows:
        row = data[title]
        res = solve(row, black_must_win=need_win)
        numbers = sorted({n for _, n in res})
        print(f"{title}: numbers {numbers}")
        for line, n in res[:3]:
            print(f"   {line}  -> {n}")
        if len(numbers) == 1 and title != "Example":
            print(f"   letter: {letter(title, numbers[0])}")
