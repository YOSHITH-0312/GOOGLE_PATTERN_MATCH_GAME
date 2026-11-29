# Week 2: Knowledge Graph

**Answer: LORD**

**Author:** Yoshith, B.Tech (AI/ML specialization), Sreenidhi University
**Contact:** https://www.linkedin.com/in/yoshith-boyina-06a011417/
**Solved with:** Claude (Anthropic) as a study companion. I read the clues and checked the reasoning, and Claude helped decode the graph, test word guesses and verify the result in code.

## Puzzle

"Can you help our AI understand the wealth of semantic connections in Google's Knowledge Graph?" A graph of about 60 nodes is given with only a letter count in each node and coloured lines between them. A small training example uses emoji, and a diagram at the bottom shows how the six green `(?)` nodes combine into the answer. The original PDF is in `puzzle/`.

## What the training example teaches

| Line | Meaning | Example |
|------|---------|---------|
| Red dashed | is an example of | planets → Earth |
| Green solid | has inside it | water → hydrogen |
| Orange solid | forms a phrase or compound, X then Y | light → house |
| Blue dashed | is used for or to measure | thermometer → temperature |
| Sky-blue dotted | symbol of | Libra → scales |

- `(6)` means a 6-letter word.
- `(2 5)` means two words of 2 and 5 letters.
- `*` means the word is plural, as in the training legend (houses, not house).

## Method

1. **Get the real data.** The PDF's "GraphViz link" holds the whole graph inside its URL. `code/decode_graph.py` decodes it to `data/graph.dot`, with every node and edge, and no internet needed.
2. **Find the categories first.** Nodes with red lines going out are plural categories (`*`). Their members and letter counts identify them: `(14)*` with Gemini and Libra is constellations, `(7)*` with Earth and Mercury is planets, `(8)*` with hydrogen and gold is elements.
3. **Cross-check with the other line types.** Each solved node confirms its neighbours. Taurus → bull and Cancer → crab (symbol), thermometer → temperature (measure), light → house (phrase).
4. **Verify.** `code/check_solution.py` compares all my words with the graph's letter counts. Every node matches, with 0 mismatches.
5. **Solve the six green nodes.** Each fits all of its incoming lines.
6. **Use the bottom diagram.** Three words feed a centre word, which feeds three more.

## The six green answer nodes

| Node | Word | Evidence |
|------|------|----------|
| AD | land | Earth has land, Greenland, landmass |
| AQ | time | second and watch measure it, space time |
| CD | star | nebulae and constellations contain stars, starlight |
| AT | kelvin | SI unit that measures temperature |
| BC* | flies | animals, fruit fly, housefly |
| BQ* | rings | Saturn's rings, bull ring, tree rings |

## The bottom diagram

- Inputs: land, time, star → **landlord, Time Lord, Star-Lord**
- Outputs: **Lord of the Flies, Lord of the Rings, Lord Kelvin**

The one word that fits all six is **LORD**.

## How to run the code

Requires Python 3.8 or newer. Nothing to install.

```bash
cd week-02/code
python check_solution.py
```

Expected output:

```
Length mismatches: 0
Green answer nodes: AD=land, AQ=time, AT=kelvin, BC=flies, BQ=rings, CD=star
Center word: LORD
```

To rebuild `data/graph.dot` from the puzzle's link:

```bash
python decode_graph.py "<full GraphViz link>" > ../data/graph.dot
```

(`decode_graph.py` reverses lz-string compression with no network access.)

## Files

```
week-02/
├── README.md
├── puzzle/            <- original knowledge_graph.pdf and screenshots
├── data/
│   ├── graph.dot      <- decoded graph from the puzzle link
│   └── node_words.csv <- my word for each node, with the evidence
└── code/
    ├── decode_graph.py
    └── check_solution.py
```

## What I learned

- A puzzle's link can contain its whole data, so check hyperlinks in the PDF.
- Solve from the best-anchored nodes outward: categories first, then their members.
- Matching every word to its node's letter count is a strong check.
- The final step used the last diagram: find the word that fits every clue at once.

## Credits

Puzzle: Google Pattern Match (10-week online puzzle hunt). Worked through by Yoshith with Claude (Anthropic) as a study companion.
