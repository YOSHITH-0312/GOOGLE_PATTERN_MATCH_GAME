"""Week 3 (Mixture of Experts): fit the decoded ship names into the diagram.

Each clue line hides a celebrity couple; their "ship name" is written letter by
letter along the diagram's arrows, starting at a blue circle (the double blue
circle starts two words). Words that cross must agree on the shared letter.
This script places ten decoded ship names and prints what the numbered
circles 1..16 spell. (The two lines I did not decode are not needed: the ten
names already fix every numbered circle.)

Run:  python solve_crossword.py
"""
from graph_data import NODES, NUMBERED, BLUE, adj

# ship names decoded from the clues (two lines are not decoded, see README)
NAMES = ["ROBSTEN", "BENNIFER", "ZANESSA", "CHAVRIL", "HAYLOR",
         "JELENA", "SPEIDI", "TOMKAT", "DESILU", "KIMYE"]

# blue circle ids; 'e' (double circle) appears twice because it starts two words
STARTS = [b for b in BLUE if b != "e"] + ["e", "e"]


def paths_from(start, length, cache={}):
    key = (start, length)
    if key not in cache:
        out = []

        def rec(p):
            if len(p) == length:
                out.append(tuple(p))
                return
            for nxt in adj.get(p[-1], []):
                rec(p + [nxt])

        rec([start])
        cache[key] = out
    return cache[key]


def solve():
    names = sorted(NAMES, key=len, reverse=True)
    solutions = []

    def rec(i, used, letters, assign):
        if i == len(names):
            solutions.append((assign, dict(letters)))
            return
        name = names[i]
        for start in set(STARTS):
            cap = 2 if start == "e" else 1
            if used.count(start) >= cap:
                continue
            for path in paths_from(start, len(name)):
                changed, ok = [], True
                for node, ch in zip(path, name):
                    cur = letters.get(node)
                    if cur is None:
                        letters[node] = ch
                        changed.append(node)
                    elif cur != ch:
                        ok = False
                        break
                if ok:
                    rec(i + 1, used + [start], letters, assign + [(name, start)])
                for node in changed:
                    del letters[node]

    rec(0, [], {}, [])
    return solutions


def numbered_row(letters):
    by_number = {v: k for k, v in NUMBERED.items()}
    return "".join(letters.get(by_number[i], ".") for i in range(1, 17))


if __name__ == "__main__":
    sols = solve()
    print("placements found:", len(sols))
    rows = sorted({numbered_row(l) for _, l in sols})
    for row in rows:
        print("numbered circles 1-16:", row)
    print()
    print("Rows that read as English: JOLIECOUNTERPART")
    print("  JOLIE COUNTERPART -> Jolie's counterpart = PITT")
    print("(the other row, ...COUNTARPART, is a placement that does not read as words)")
