# Week 1: Image Recognition

**Answer: WASTERS**

## Puzzle

Seven arrangements of pictures show frozen Towers of Hanoi games. The story: an AI team built towers of conv layers but placed them wrongly, so rebuild them as efficiently as possible. The original PDF and screenshots are in `puzzle/`.

## Hints

1. Each image clues a word (one image clues two). Look for shared letters and order the words large to small.
2. Every word has a different length. Each is the next longer word with one letter removed and the rest rearranged. Shorter words sit on top.
3. Each arrangement is an intermediate Hanoi state. The seven longest words are linked to things at the seven map points. Count the moves to rebuild each full tower on the correct peg, and order the images as the diagram suggests.

## Method

1. Decode each picture into a word and build the word ladder.
2. Word length equals disk size, so each ladder gives the tower's disks.
3. The longest word names a real tower, which gives a map point and a target peg (left, middle or right band).
4. Count the minimum moves to rebuild the tower on that peg (checked with `code/hanoi_check.py`).
5. Add the offset from the diagram and read the number as a letter (A=1 ... Z=26).
6. The short-to-tall bars mean ordering by the real towers' heights.

## Results

| Order | Tower | Height | Longest word | Moves | Offset | Letter |
|-------|-------|--------|--------------|-------|--------|--------|
| 1 | Turtle Tower, Hanoi | ~15 m | turtle | 57 | -34 | W |
| 2 | Leaning Tower, Pisa | 56 m | leaning | 111 | -110 | A |
| 3 | Reunion Tower, Dallas | 171 m | reunion | 16 | +3 | S |
| 4 | Terminal Tower, Cleveland | 216 m | terminal | 98 | -78 | T |
| 5 | The Shard, London | 310 m | (glass picture) | 171 | -166 | E |
| 6 | Willis Tower, Chicago | 442 m | willis | 62 | -44 | R |
| 7 | Canton Tower, Guangzhou | 604 m | canton | 52 | -33 | S |

## Word ladders (smallest to largest)

- Canton: A, AC, CAT, COAT, CANTO, CANTON
- Leaning: N, IN, NIL, NAIL, ALIEN, GENIAL, LEANING
- Reunion: O, OR, ORE, EURO, ROUEN, NEURON, REUNION
- Terminal: T, TE, TEA, TEAR, ALERT, ANTLER, LATRINE, TERMINAL
- Shard: A, RA, RAT, STAR, TRASH, HEARTS, THREADS, plus the glass picture
- Turtle: R, UR, RUT, TRUE, UTTER, TURTLE
- Willis: I, LI, ILL, SILL, WILLS, WILLIS

## Worked example: Canton Tower (52 moves)

Disks 1 to 6. Left peg: COAT (4) on CANTON (6). Middle: CAT (3). Right: A (1), AC (2), CANTO (5). Target: right peg.

1. Move disk 3 onto the left peg (1), then disks 1 and 2 onto it (3).
2. Move disk 5 to the middle peg (1).
3. Move disks 1 to 4 onto the middle peg (15).
4. Move CANTON to the right peg (1).
5. Move disks 1 to 5 onto it (31).

Total 52. Then 52 + (-33) = 19, the 19th letter, **S**.

## Hanoi counting rule

To put disk k on a peg: move all smaller disks onto the third peg, move disk k, then bring the smaller disks back on top. Each smaller-disk step is the same problem one size down. A full tower of n disks takes 2^n - 1 moves.

## How to run the code

`code/hanoi_check.py` recounts the moves for all seven towers and rebuilds the answer. It uses only the Python standard library, so there is nothing to install.

**Requirements:** Python 3.8 or newer.

```bash
git clone https://github.com/YOSHITH-0312/Pattern-Match_10-week-online-puzzle-hunt-created-by-Google.git
cd Pattern-Match_10-week-online-puzzle-hunt-created-by-Google
python week-01/code/hanoi_check.py
```

On some systems the command is `python3` instead of `python`.

**Expected output:**

```
Turtle      15 m  moves= 57  offset=  -34  letter=W
Leaning     56 m  moves=111  offset= -110  letter=A
Reunion    171 m  moves= 16  offset=    3  letter=S
Terminal   216 m  moves= 98  offset=  -78  letter=T
Shard      310 m  moves=171  offset= -166  letter=E
Willis     442 m  moves= 62  offset=  -44  letter=R
Canton     604 m  moves= 52  offset=  -33  letter=S
Answer: WASTERS
```

**How it works:** each tower is stored as three pegs (left, middle, right), listed top to bottom, with word lengths as disk sizes. The script tries every legal move, breadth-first, until the full tower sits on the target peg, so the first solution it finds is the shortest. It then adds the offset and converts the number to a letter (A=1).

To test another state, edit the `TOWERS` list at the bottom of the file.

## Wrong guesses

PATTERN, RECURSION, RESTAMP, RUNTIME, CONVOLUTION, SECTION

## What I learned

- Check that every intermediate number is a valid letter; it exposes mistakes early.
- The final hint (the bar diagram) decided the ordering: real tower heights.
- A short brute-force program is a good way to verify hand calculations.

