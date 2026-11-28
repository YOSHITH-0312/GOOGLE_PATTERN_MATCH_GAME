"""Week 1 checker: minimum Towers of Hanoi moves for each arrangement.

Each state lists the three pegs (left, middle, right) top to bottom.
Disk numbers are word lengths. goal is the target peg (0=left, 1=middle, 2=right).
"""
from collections import deque


def min_moves(pegs, goal):
    start = tuple(tuple(p) for p in pegs)
    disks = tuple(sorted(d for p in pegs for d in p))
    target = [(), (), ()]
    target[goal] = disks
    target = tuple(target)
    seen = {start: 0}
    queue = deque([start])
    while queue:
        s = queue.popleft()
        if s == target:
            return seen[s]
        for i in range(3):
            if not s[i]:
                continue
            for j in range(3):
                if i == j or (s[j] and s[j][0] < s[i][0]):
                    continue
                t = list(s)
                t[j] = (s[i][0],) + s[j]
                t[i] = s[i][1:]
                t = tuple(t)
                if t not in seen:
                    seen[t] = seen[s] + 1
                    queue.append(t)


# (tower, height_m, pegs, goal, offset), already in height order
TOWERS = [
    ("Turtle",   15, [[6], [2, 3], [1, 4, 5]],       2, -34),
    ("Leaning",  56, [[2], [1, 4, 6], [3, 5, 7]],    1, -110),
    ("Reunion", 171, [[6, 7], [1, 2, 3, 4], [5]],    0, 3),
    ("Terminal", 216, [[3, 4, 5, 8], [1], [2, 6, 7]], 0, -78),
    ("Shard",   310, [[1, 3, 7], [4, 6], [2, 5, 8]], 1, -166),
    ("Willis",  442, [[2, 5], [6], [1, 3, 4]],       0, -44),
    ("Canton",  604, [[4, 6], [3], [1, 2, 5]],       2, -33),
]

word = ""
for name, height, pegs, goal, offset in TOWERS:
    moves = min_moves(pegs, goal)
    letter = chr(ord("A") + moves + offset - 1)
    word += letter
    print(f"{name:9} {height:4} m  moves={moves:3}  offset={offset:5}  letter={letter}")
print("Answer:", word)
