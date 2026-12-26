#!/usr/local/bin/python3

import numpy as np
import sys
sys.path.append('../..')
from collections import defaultdict
from collections import deque
import math
import common.common as common
import matplotlib.pyplot as plt



def main(infile, Solution=[-1, -1]):
    S1 = 0
    S2 = 0

    E1 = Solution[0]
    E2 = Solution[1]
   
    with open(infile) as f:
        lines = ((f.read().strip()).split('\n'))

    assert len(lines) == 1

    line = list(map(int, (lines[0].split())))

    seen = set()
    D = {}
    iters = 0
    while True:
        lh = ','.join([str(i) for i in line])
        if lh in seen:
            S1 = iters
            S2 = iters - D[lh]
            break
        seen.add(lh)
        D[lh] = iters
        iters += 1

        maxi = line.index(max(line))
        maxv = line[maxi]
        line[maxi] = 0
        st = (maxi + 1)%len(line)
        for i in range(maxv):
            ni = (st + i)%len(line)
            line[ni] += 1
  
    
    print(infile)
    print("------------- A -------------")
    print('S1 ', S1, common.slncheck(S1, E1))
    print("------------- B -------------")
    print('S2 ', S2, common.slncheck(S2, E2))
    print("-----------------------------")


if __name__ == "__main__":

    if len(sys.argv) > 1:
        infile = sys.argv[1]
        if infile.endswith('.'):
            infile += 'txt'
        Sln = common.slnget(infile)
        main(infile, Solution=Sln)
    else:
        main('test.txt', [-1, -1])
