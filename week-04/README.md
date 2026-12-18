# Week 4: Playing Games

**Answer: MCQUEEN**

**Author:** Yoshith, B.Tech (AI/ML specialization), Sreenidhi University
**Contact:** https://www.linkedin.com/in/yoshith-boyina-06a011417/
**Solved with:** Claude (Anthropic) as a study companion. I read the clues and checked the reasoning, and Claude helped work out the rules, search for mates and verify the scoring in code.

> Status: three of the seven letters (C, N, E) and the worked example are reproduced by the code in this folder. The other solutions come from my working notes and are marked as such below; one puzzle (Eking out your stalemate) is unresolved.

## Puzzle

Seven chess puzzles plus a worked example, all with a Go-style twist ("our AI seems to have captured some confusion about the rules"). Each puzzle ends with a score, and a final line says: **(your score - opponent's score - 0.5) -> Name**. The original PDF is in `puzzle/`.

## Hint used

> These are standard chess puzzles, except that one additional rule has been added and a scoring system is applied at the end of the game. Both come from another relevant game. Pieces move just like normal in chess, and are never added to the board. Pawn promotion, en passant and castling are never relevant. Try to understand the example puzzle first.

## The rules (worked out from the example)

- Pieces move and capture as in normal chess.
- **Go capture:** after every move, any group of same-colour pieces (joined up, down, left, right) with no empty square next to it is captured. The opponent's groups are checked first, then your own (self-capture is allowed, and gives the opponent prisoners).
- A move is illegal if it leaves your own king attacked.
- **Score** = territory + pieces captured, plus **6.5 komi for White**. Territory is an empty region bordered by only one colour. Pieces are never considered dead.

Check on the example: White plays Nxf6, Black must reply Kxc6, White plays Qxc2 mate. White gets 11 territory + 13 captures + 6.5 = 30.5 and Black gets 5 + 1 = 6, exactly as the PDF shows. White also has only two legal moves at the start, so "escaping check" only makes sense with the Go rule.

## Extracting the letters

For each puzzle take **number = your score - opponent's score - 0.5**, then use it as a position in the puzzle's own title (spaces and hyphens removed). Example: "Setting a trap" with number 6 gives S-E-T-T-I-**N** = N. The seven letters, in puzzle order, spell the answer.

## Results

| Puzzle | Solution | Number | Letter | Check |
|--------|----------|--------|--------|-------|
| Threat of Encirclement | 1. bxc4# | 17 | M | from notes |
| Fencing Mastery (Black) | 1... Be7 2. c5 Nd5# | 4 | C | reproduced in code |
| Refining your ambush technique | 1. Bf3 Ke5 2. Be4 Kd6 3. Bd5 Kc7 4. Bc6# | 25 | Q | from notes |
| Taking you with me | 1. dxc3 h5 2. cxd5 h4 3. c4 h3 4. bxa7 h2# | 9 | U | from notes |
| Self-sacrifice | 1. Ne6 Kf7 2. Be5 Kf8 3. Qg8# | 2 | E | reproduced in code |
| Eking out your stalemate | unresolved | ? | E | inferred from the word |
| Setting a trap | 1. Nd5 Qxd5 2. Qf5# | 6 | N | reproduced in code |

Reading the letters in order gives **M C Q U E E N**.

**Fencing Mastery** asks for a mate in 2 where Black also scores higher than White. Several mates in 2 exist; only 1... Be7 2. c5 Nd5# gives Black 11 against White's 6.5.

**The gap:** in Eking out your stalemate the nearest move is 1. Kxe3, but Black can still answer Rf4, so it is not a stalemate under the rules above. It would also give the number 7, which does not pick E. Either a rule is missing that only matters there, or the puzzle has a flaw. The other six letters leave little doubt about the word.

## How to run the code

Requires Python 3.8 or newer and the `chess` package.

```bash
pip install chess
cd week-04/code
python solve_puzzles.py
```

Expected output (about 20 seconds):

```
Example: numbers [24.0]
   h5f6 d5c6 b2c2  -> 24.0
Setting a trap: numbers [6.0]
   e3d5 b3d5 h3f5  -> 6.0
   letter: N
Fencing Mastery: numbers [4.0]
   h4e7 c4c5 f4d5  -> 4.0
   letter: C
Self-sacrifice: numbers [2.0]
   d8e6 f8f7 h2e5 f7f8 c4g8  -> 2.0
   letter: E
```

## Files

```
week-04/
├── README.md
├── puzzle/                 <- original playing_games.pdf and hint screenshot
├── data/
│   └── positions.csv       <- the eight positions (FEN) from the PDF links
└── code/
    ├── go_chess.py         <- chess plus Go capture and scoring engine
    └── solve_puzzles.py    <- solves the example and three puzzles, prints letters
```

`positions.csv` lists "Taking you with me" with moves 0 because it is not a plain mate-in-N puzzle (Black's h-pawn moves every turn), so the code does not solve it.

## What I learned

- Read the hint first: "one additional rule and a scoring system from another game" pointed straight at Go capture, territory and komi.
- The worked example is the best test of a rule guess: matching 30.5 and 6 exactly confirmed the rules.
- A first wrong guess (ALPHAGO, from the theme alone) showed why the numbers must be computed, not guessed.
- A letter extracted from the puzzle's own title is a nice self-check: three independent computations (6, 4, 2) all gave valid letters.

## Wrong guesses

ALPHAGO

## Credits

Puzzle: Google Pattern Match (10-week online puzzle hunt). Worked through by Yoshith with Claude (Anthropic) as a study companion.
