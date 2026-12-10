#!/usr/local/bin/python3

import numpy as np
import sys
sys.path.append('../..')
from collections import defaultdict
from collections import deque
import math
import common.common as common
import matplotlib.pyplot as plt


dirs = [(-1,0), (1,0), (0,-1), (0,1)]

def solve(G, st):
    R = len(G)
    C = len(G[0])
    r, c = st
    best = 1000000
    SEEN = set()
    Q = deque()
    Q.append((r,c,0))
    while Q:
        r, c, d = Q.popleft()
        if d > best:
            continue
        if (r,c,d) in SEEN:
            continue
        #printg(G, (r,c))
        SEEN.add((r,c,d))
        for dr, dc in dirs:
            rr, cc = r+dr, c+dc
            if not (0<=r<R and 0<=c<C):
                continue
            ch = G[rr][cc]
            if ch == '#' or ch == '@':
                continue
            if ch == 'S':
                if d + 1 < best:
                    best = d + 1
                break
            Q.append((rr,cc, d+1))
    return best
            
   

def printg(G, pos):
    rr, cc = pos
    ch = G[rr][cc]
    G[rr][cc] = '@'
    print('------------')
    R = len(G)
    C = len(G[0])
    for r in range(R):
       print(''.join(G[r]))
    print('------------')
    G[rr][cc] = ch

def main(infile, Solution=[-1, -1]):
    S1 = 0
    S2 = 0

    E1 = Solution[0]
    E2 = Solution[1]
   
    with open(infile) as fin:
        mazes = ((fin.read().strip()).split('\n\n'))


    score = 1
    for maze in mazes:
        print(maze)
        G = [[x for x in line] for line in maze.split('\n')]
        R = len(G)
        C = len(G[0])
        print(R,C)

        start = []
        moves = 0
        for r in range(R):
            for c in range(C):
                if G[r][c] == '@':
                    start.append((r,c))

        for st in start:
            res = solve(G, st)
            print(res)
            moves += res
        score *= moves
        print('moves', moves, 'score', score)
        
    S1 = score
    #printg(G)



   
    
  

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
