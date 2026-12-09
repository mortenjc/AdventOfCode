#!/usr/local/bin/python3

import numpy as np
import sys
sys.path.append('../..')
from collections import defaultdict
from collections import deque
import math
import common.common as common
import matplotlib.pyplot as plt


def printg(G):
    print('------------')
    R = len(G)
    C = len(G[0])
    for r in range(R):
       print(''.join(G[r]))
    print('------------')

def main(infile, Solution=[-1, -1]):
    S1 = 0
    S2 = 0

    E1 = Solution[0]
    E2 = Solution[1]
   
    with open(infile) as fin:
        lines = ((fin.read().strip()).split('\n'))


    G = [[x for x in line] for line in lines]
    R = len(G)
    C = len(G[0])
    print(R,C)

    conn = {
        frozenset(((1,0), (0,1))): 'F',
        frozenset(((1,0), (0,-1))): '7',
        frozenset(((-1,0), (0,-1))): 'J',
        frozenset(((-1,0), (0,1))): 'L',
        frozenset(((0,1), (0,-1))): '-',
        frozenset(((-1,0), (1,0))): '|'
    }

    OK = set()
    for edges, ch in conn.items():
        for dr, dc in edges:
            OK.add((ch, -dr, -dc))
    print(OK)

    dirs = [(-1,0), (1,0), (0,-1), (0,1)]

    while True:
        changed = False
        for r in range(R):
            for c in range(C):
                if G[r][c] != '.':
                    continue
                possible = set()
                definite = set()
                for dr, dc in dirs:
                    rr, cc = r+dr, c+dc
                    if not (0<=rr<R and 0<=cc<C):
                        continue
                    if G[rr][cc] == '.':
                        possible.add((dr,dc))
                    elif (G[rr][cc], dr, dc) in OK:
                        definite.add((dr,dc))

                if len(definite) == 2:
                    ch = conn[frozenset(definite)]
                    G[r][c] = ch
                    #print(f'({r},{c})','definite', definite, ch)
                    changed = True
                    #printg(G)
                elif len(definite|possible) == 2:
                    ch = conn[frozenset(definite|possible)]
                    G[r][c] = ch
                    #print(f'({r},{c})','def|poss', definite|possible, ch)
                    changed = True
                    #printg(G)

        if not changed:
            break        

    cost = {'|':2, '-':3, 'F': 5, '7':7, 'L':11, 'J':13} 
    for r in range(R):
        for c in range(C):
            ch = G[r][c]
            if ch in cost:
                S1 += cost[ch]*(1 + r + 1000*c)


    print(infile)
    print("------------- A -------------")
    print('S1 ', S1, common.slncheck(S1, E1))
    print("------------- B -------------")
    print('S2 ', S2, common.slncheck(S2, E2))
    print("-----------------------------")


if __name__ == "__main__":

    if len(sys.argv) > 1:
        infile = sys.argv[1]
        Sln = common.slnget(infile)
        main(infile, Solution=Sln)
    else:
        main('test.txt', [-1, -1])
