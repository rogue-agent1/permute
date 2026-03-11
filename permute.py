#!/usr/bin/env python3
"""permute - Generate permutations and combinations. Zero deps."""
import sys, itertools, math

def main():
    if len(sys.argv) < 3:
        print("Usage: permute.py <perm|comb|count> <items> [-r N]"); sys.exit(1)
    cmd = sys.argv[1]
    items = sys.argv[2].split(",")
    r = len(items)
    if "-r" in sys.argv: r = int(sys.argv[sys.argv.index("-r")+1])
    if cmd == "count":
        p = math.perm(len(items), r)
        c = math.comb(len(items), r)
        print(f"Items: {len(items)}, Choose: {r}")
        print(f"Permutations: {p}")
        print(f"Combinations: {c}")
    elif cmd == "perm":
        for p in itertools.permutations(items, r):
            print(" ".join(p))
    elif cmd == "comb":
        for c in itertools.combinations(items, r):
            print(" ".join(c))

if __name__ == "__main__":
    main()
