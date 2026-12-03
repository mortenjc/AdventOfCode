#!/usr/local/bin/python3

import numpy as np
import sys
from collections import defaultdict
import math


def check(S, E):
    if E == -1:
        return ''
    return ' - PASS' if S == E else f' - FAIL expected {E}'


def printG(G):
    for l in G:
        print(''.join(l))

def main(infile, Solution=[-1, -1]):
    S1 = 0
    S2 = 0
    E1 = Solution[0]
    E2 = Solution[1]

    with open(infile) as fin:
        lines = ((fin.read().strip()).split('\n'))

    R = len(lines)
    C = len(lines[0])
    G = [ [x for x in line] for line in lines]

    P = []
    for r in range(R):
        for c in range(C):
            if G[r][c] == '#':
                P.append((r, c))

    for p1 in P:
        for p2 in P:
            r1, c1 = p1
            r2, c2 = p2

            dr = r2 - r1
            dc = c2 - c1
            if r1 < r2 and c1 < c2 and dr == dc and G[r2][c1] == '#' and G[r1][c2] == '#':
                S1 += 1

    for p1 in P:
        for p2 in P:
            if p1 == p2:
                continue
            r1, c1 = p1
            r2, c2 = p2

            dr, dc = r2 - r1, c2 - c1
            r3, c3  = r2 + dc, c2 - dr
            r4, c4 = r3 - dr, c3 - dc
 
            if (r3, c3) in P and (r4, c4) in P:
                S2 += 1
    S2 = S2 // 4
    


    print(infile)
    print("------------- A -------------")
    print('S1 ', S1, check(S1, E1))
    print("------------- B -------------")
    print('S2 ', S2, check(S2, E2))
    print("-----------------------------")


if __name__ == "__main__":

    if len(sys.argv) > 1:
        infile = sys.argv[1]
        main(infile)
    else:
        # main('test.txt', [5, -1])
        # main('test2.txt', [30, -1])
        main('test3.txt', [5, 6])
        main('test4.txt', [0, 1])
        main('test5.txt', [-1, 196])