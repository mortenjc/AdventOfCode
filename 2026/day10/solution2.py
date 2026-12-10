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

def solve(G, start):
    R = len(G)
    C = len(G[0])
    L = len(start)

    Q = deque()
    best = 1000000
    SEEN = set()

    Q.append((start, 0,  1, 0))
    Q.append((start, 0, -1, 0))
    Q.append((start, 0,  0, 1))
    Q.append((start, 0,  0,-1))
    
    while Q:
        poss, d, dr, dc = Q.popleft()
        print(poss, d, dr, dc)
        if d >= best:
            assert True == False
            continue

        assert len(poss) == L
        if all([G[a][b] == 'S' for a,b in poss]):
                print(f'goal {d=}')
                if d < best:
                    best = d
        # if (frozenset(poss), dr, dc) in SEEN:
        #     print('positions seen before')
        #     continue
        # SEEN.add((frozenset(poss), dr, dc))
        # printg(G, poss)
        
        for dr, dc in dirs:
            np = []
            assert len(poss) == L
            for r,c in poss:
                rr, cc = r+dr, c+dc
                if not (0<=rr<R and 0<=cc<C):
                    np.append((r,c))
                    continue
                ch = G[rr][cc]
                if ch == '#' or ch == '@':
                    np.append((r,c))
                    continue
                np.append((rr,cc))
            #print(np)
            assert len(np) == L
            Q.append((np, d+1, dr, dc))
        
    return best
            
   

def printg(G, pos):
    print('------------')
    R = len(G)
    C = len(G[0])
    for r in range(R):
        l = ''
        for c in range(C):
            ch = G[r][c]
            if any([r==x and c==y for x,y in pos]):
                l += '@'
            else:
                l += G[r][c] if ch != '@' else '.'
        print(l)
    print('------------')

def main(infile, Solution=[-1, -1]):
    S1 = 0
    S2 = 0

    E1 = Solution[0]
    E2 = Solution[1]
   
    with open(infile) as fin:
        mazes = ((fin.read().strip()).split('\n\n'))


    score = 1
    for i, maze in enumerate(mazes):
        if i >0:
            break
        print('============================')
        #print(maze)
        G = [[x for x in line] for line in maze.split('\n')]
        R = len(G)
        C = len(G[0])
        #print(R,C)

        start = []
        moves = 0
        for r in range(R):
            for c in range(C):
                if G[r][c] == '@':
                    start.append((r,c))


        res = solve(G, start)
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
