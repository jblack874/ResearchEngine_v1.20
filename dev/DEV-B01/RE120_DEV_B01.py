# RE120 DEV-B01 | Synthetic hand decisions only | No trial or host qualification
# Exact score and stop functions from Candidate 03 src/dealer.py
# Full module SHA256 1fddccabb10b8ea7a10d3e5234f6260350fc467496cc81991bc4bfc243b9a9fb
# Predict the answers for A+6 and A+6+10 before running.
def score(low,ace):
    soft=ace and low<=11
    return low+10*int(soft),soft

def stop(low,ace,size,rule):
    t,soft=score(low,ace)
    if t>21:return 0
    if size==2 and t==21:return 6
    if t<17 or (rule=='H17' and t==17 and soft):return None
    return t-16

# Independent fixed answers. Rank 1 denotes an ace. No sampling or external inputs.
labels = {None:"HIT", 0:"BUST", 1:"STAND17", 2:"STAND18",
          3:"STAND19", 4:"STAND20", 5:"STAND21", 6:"NATURAL"}
hands = (
    ((1,6),    17, True,  1, None),
    ((1,6,10), 17, False, 1, 1),
    ((1,10),   21, True,  6, 6),
    ((1,5,5),  21, True,  5, 5),
    ((10,6),   16, False, None, None),
    ((10,6,6), 22, False, 0, 0),
)
print("HAND     TOTAL KIND S17 H17")
for cards,total,soft,s17,h17 in hands:
    low,ace = sum(cards),1 in cards
    value,kind = score(low,ace)
    a,b = (stop(low,ace,len(cards),rule) for rule in ("S17","H17"))
    if (value,kind,a,b)!=(total,soft,s17,h17):
        raise SystemExit(2)
    name = "+".join("A" if c==1 else str(c) for c in cards)
    print(name.ljust(8),value,"SOFT" if kind else "HARD",labels[a],labels[b])
print("DEV_B01_PASS hands=6 decisions=12 trial=HOLD")
