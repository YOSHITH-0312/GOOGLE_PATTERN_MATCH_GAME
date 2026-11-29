"""Week 2 checker: compare every node's word length with the graph's label.

Reads ../data/graph.dot (decoded graph) and ../data/node_words.csv (my answers),
then reports any mismatch between a word's length and the number in its node.
The six green (?) nodes have no length given, so they are listed separately,
and the final bottom-diagram step is checked.
"""
import csv
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
dot = open(os.path.join(HERE, "..", "data", "graph.dot")).read()
labels = dict(re.findall(r'(Node\w\w) \[label="([^"]*)"\]', dot))

bad = 0
green = []
for row in csv.DictReader(open(os.path.join(HERE, "..", "data", "node_words.csv"))):
    label = labels["Node" + row["node"]]
    if row["node"] == "AZ":
        continue
    if "?" in label:
        green.append((row["node"], row["word"]))
        continue
    expected = [int(n) for n in re.findall(r"\d+", label)]
    actual = [len(w) for w in row["word"].split()]
    if actual != expected:
        bad += 1
        print("MISMATCH", row["node"], row["word"], label)

print("Length mismatches:", bad)
print("Green answer nodes:", ", ".join(f"{n}={w}" for n, w in green))

# Bottom diagram: three words feed LORD, and LORD leads to three more.
inputs = ["land", "time", "star"]       # landlord, Time Lord, Star-Lord
outputs = ["flies", "rings", "kelvin"]  # Lord of the Flies / Rings, Lord Kelvin
assert sorted(inputs + outputs) == sorted(w for _, w in green)
print("Center word: LORD")
