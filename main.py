import os

# Penney's game in one line: the second player picks THH against the first
# player's HHT, then 999 coin-flip races decide the winner. Non-transitive:
# THH beats HHT about 3 times in 4, so the second move wins.
LINE = "import random;random.seed(42);w=sum((lambda s='':([s:=s+random.choice('HT')for _ in range(99)if'THH'not in s and'HHT'not in s],s.endswith('THH'))[1])()for _ in range(999));print(f\"Penney: THH beats HHT in {w/999:.1%} of 999 races — the second move wins 3 times in 4\")"

out = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
with open(out, "w", encoding="utf-8") as f:
    f.write(LINE)
