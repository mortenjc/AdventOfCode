#!/usr/local/bin/python3

import numpy as np
import sys
sys.path.append('../..')
from collections import defaultdict
from collections import deque
import math
import common.common as common
import matplotlib.pyplot as plt
import hashlib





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

    S1 = ''
    S2 = ''
    for c in range(C):
        D = defaultdict(int)
        for r in range(R):
            ch = G[r][c]
            D[ch] +=1
        S1 += max(D, key=D.get)
        S2 += min(D, key=D.get)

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
