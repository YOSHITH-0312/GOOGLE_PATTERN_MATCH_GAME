# Week 3: Mixture of Experts

**Answer: PITT** (Jolie's counterpart)

**Author:** Yoshith, B.Tech (AI/ML specialization), Sreenidhi University
**Contact:** https://www.linkedin.com/in/yoshith-boyina-06a011417/
**Solved with:** Claude (Anthropic) as a study companion. I read the clues and checked the reasoning, and Claude helped decode the clues, test word placements and verify the diagram fit in code.

> Status: PITT is my derived answer. Two of the twelve clue lines are not decoded (see below); the answer does not depend on them.

## Puzzle

Twelve text clues and a diagram of 47 circles joined by arrows, 16 of them numbered in red and 12 starting points in blue (one is a double circle). A small inset shows a parent circle with a left arrow "???..." and a right arrow "...???". The original PDF is in `puzzle/`.

## Hints used

1. Each clue line is formed by interspersing the words of two clues, each kept in order. The two answers, said aloud, are paired up.
2. Each pair suggests (sometimes by homophone) the last names of a celebrity couple. One single word representing the couple is entered into the diagram, following the arrows from a blue circle.
3. Each couple has a ship name, a portmanteau of their first names. Which half of the couple each word belongs to helps place the letters. The double blue circle starts two words.

## Method

1. **Split each line into two clues** and decode them as sounds. Example: "Insurance candy dispenser that's duck's short comment" splits into *Aflac* (insurance, duck's comment) and *Pez* (candy dispenser), which sound like Affleck and Lopez, giving **Bennifer**.
2. **Check the length.** Each ship name has exactly one more letter than the clue has words, because each word is one arrow. This confirmed the decoding for every line I solved.
3. **Fit the names into the diagram** like a crossword. Each name starts at a blue circle, follows arrows, and shared circles must hold the same letter. `code/solve_crossword.py` tries every placement of the ten decoded names.
4. **Read the red numbers.** In the fitting placement, circles 1 to 16 spell **J O L I E C O U N T E R P A R T**: "Jolie counterpart".
5. **Answer.** Angelina Jolie's counterpart is Brad **Pitt**.

## The decoded couples

| Line | Ship name | Couple | How the clue sounds |
|------|-----------|--------|---------------------|
| 1 | Bennifer | Affleck / Lopez | Aflac, Pez |
| 2 | Chavril | Kroeger / Lavigne | Kroger (owns Ralphs), love |
| 4 | Desilu | Arnaz / Ball | formal dance = ball, bandleader |
| 5 | Haylor | Styles / Swift | stiles (entrances into paddocks), rapid = swift |
| 6 | Jelena | Bieber / Gomez | dam builder = beaver |
| 7 | Kimye | Kardashian / West | towards sunset = west |
| 8 | Robsten | Pattinson / Stewart | Patton's son, Stuart Little |
| 10 | Speidi | Pratt / Montag | British fool, Garfield hates Mondays (German) |
| 11 | TomKat | Cruise / Holmes | seafaring vacation, famous detective |
| 12 | Zanessa | Efron / Hudgens | "eff" + Ron, "huh" + jeans |

Lines 3 ("Orally attack from Ryu's...") and 9 ("Pull wire wool over...") are not decoded. Their ship names have 8 letters each. The full table is in `data/clue_decoding.csv`.

## How to run the code

Requires Python 3.8 or newer. Nothing to install.

```bash
cd week-03/code
python solve_crossword.py
```

Expected output (takes a few seconds):

```
placements found: 3
numbered circles 1-16: JOLIECOUNTARPART
numbered circles 1-16: JOLIECOUNTERPART

Rows that read as English: JOLIECOUNTERPART
  JOLIE COUNTERPART -> Jolie's counterpart = PITT
(the other row, ...COUNTARPART, is a placement that does not read as words)
```

## Files

```
week-03/
├── README.md
├── puzzle/                 <- original mixture_of_experts.pdf and hint screenshots
├── data/
│   └── clue_decoding.csv   <- every clue line, its two answers and the couple
└── code/
    ├── graph_data.py       <- the diagram: circles, arrows, numbers, blue starts
    └── solve_crossword.py  <- places the ship names and reads the numbered circles
```

## What I learned

- A hint that says "interspersed" means split the words into two ordered clues.
- Counting words against letters (words + 1 = letters) is a strong check on a decoding.
- A crossword-style fit in code can confirm a set of guesses even when some clues are still unsolved.
- Reading the numbered circles spelled a sentence, and the sentence was itself a clue to the final word.

## Wrong guesses

item, switch, sparse

## Credits

Puzzle: Google Pattern Match (10-week online puzzle hunt). Worked through by Yoshith with Claude (Anthropic) as a study companion.
