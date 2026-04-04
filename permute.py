#!/usr/bin/env python3
"""permute - Combinatorics toolkit: permutations, combinations, power sets, derangements, Catalan numbers."""
import sys, math, itertools

def factorial(n): return math.factorial(n)
def nPr(n, r): return factorial(n) // factorial(n - r) if n >= r else 0
def nCr(n, r): return factorial(n) // (factorial(r) * factorial(n - r)) if n >= r else 0
def catalan(n): return nCr(2*n, n) // (n + 1)
def derangements(n):
    if n == 0: return 1
    if n == 1: return 0
    return (n - 1) * (derangements(n-1) + derangements(n-2))
def stirling2(n, k):
    if n == 0 and k == 0: return 1
    if n == 0 or k == 0: return 0
    return k * stirling2(n-1, k) + stirling2(n-1, k-1)
def bell(n): return sum(stirling2(n, k) for k in range(n+1))

def cmd_count(args):
    if len(args) < 2: print("Usage: count <n> <r>"); return
    n, r = int(args[0]), int(args[1])
    print(f"n={n}, r={r}")
    print(f"P(n,r) = {nPr(n,r):,}")
    print(f"C(n,r) = {nCr(n,r):,}")
    print(f"n!     = {factorial(n):,}")
    print(f"n^r    = {n**r:,}")
    print(f"Multi  = C(n+r-1,r) = {nCr(n+r-1,r):,} (with replacement)")

def cmd_generate(args):
    if not args: print("Usage: generate <items> [-r N] [--type perm|comb|power]"); return
    items = list(args[0])
    r = len(items)
    mode = "perm"
    i = 1
    while i < len(args):
        if args[i] == '-r': r = int(args[i+1]); i += 2
        elif args[i] == '--type': mode = args[i+1]; i += 2
        else: i += 1
    if mode == "perm":
        for p in itertools.permutations(items, r): print(''.join(p))
    elif mode == "comb":
        for c in itertools.combinations(items, r): print(''.join(c))
    elif mode == "power":
        for r2 in range(len(items)+1):
            for c in itertools.combinations(items, r2): print(''.join(c) or '∅')

def cmd_special(args):
    n = int(args[0]) if args else 10
    print(f"{'n':>3} {'n!':>12} {'D(n)':>12} {'C(n)':>12} {'B(n)':>12}")
    print("-" * 55)
    for i in range(n + 1):
        d = derangements(i) if i <= 20 else "..."
        c = catalan(i)
        b = bell(i) if i <= 15 else "..."
        print(f"{i:>3} {factorial(i):>12,} {str(d):>12} {c:>12,} {str(b):>12}")

def cmd_pascal(args):
    n = int(args[0]) if args else 10
    for i in range(n):
        row = [nCr(i, j) for j in range(i + 1)]
        padding = " " * (n - i - 1) * 2
        print(f"{padding}{' '.join(f'{x:>3}' for x in row)}")

def main():
    if len(sys.argv) < 2 or sys.argv[1] in ('-h','--help'):
        print("Usage: permute.py <command>\n\nCommands:\n  count <n> <r>           Counting formulas\n  generate <items> [-r N] [--type perm|comb|power]\n  special [n]             Special sequences (derangements, Catalan, Bell)\n  pascal [n]              Pascal's triangle"); return
    cmds = {"count": cmd_count, "generate": cmd_generate, "special": cmd_special, "pascal": cmd_pascal}
    cmd = sys.argv[1]
    if cmd in cmds: cmds[cmd](sys.argv[2:])
    else: print(f"Unknown: {cmd}")

if __name__ == "__main__": main()
