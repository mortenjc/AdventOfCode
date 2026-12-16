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

    for i, _ in enumerate(lines):
        lines[i] = int(lines[i])

    def solve(part1):
        idx = 0
        steps = 0
        lst = lines.copy()
        l = len(lst)
        while idx >=0 and idx < l:
            jp = lst[idx]
            if not part1 and jp >= 3:
                lst[idx] -= 1
            else:
                lst[idx] += 1
            idx = idx + jp
            steps += 1
            # print('ids, jump', idx, jp)
            # print(lines)
        return steps
    
    S1 = solve(True)
    S2 = solve(False)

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
