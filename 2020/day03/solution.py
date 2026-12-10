#!/usr/local/bin/python3

import numpy as np
import sys
sys.path.append('../..')
from collections import defaultdict
from collections import deque
import math
import common.common as common
import matplotlib.pyplot as plt



def solve(G, dr, dc):
    R = len(G)
    C = len(G[0])
    count = 0
    r, c = 0, 0
    while True:
        if G[r][c%C] == '#':
            count += 1
        if r >= R-1:
            break
        r, c = r+dr, c+dc
    return count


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

    S1 = solve(G, 1, 3)
    S2 = 1
    for dr, dc in [(1,1), (1,3), (1, 5), (1, 7), (2, 1)]:
        S2 *= solve(G, dr, dc)
    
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
