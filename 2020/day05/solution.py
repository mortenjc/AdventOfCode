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
   
    with open(infile) as fin:
        lines = ((fin.read().strip()).split('\n'))

    ids = []
    for line in lines:
        rows = [x for x in range(128)]
        seats = [x for x in range(8)]
        
        for ch in line:
            rl = len(rows)
            sl = len(seats)
            if ch == 'B' and rl > 1:
                rows = rows[rl//2:]
            if ch == 'F' and rl > 1:
                rows = rows[:rl//2]
            if ch == 'L' and sl > 1:
                seats = seats[:sl//2]
            if ch == 'R' and sl > 1:
                seats = seats[sl//2:]

        score = rows[0]*8 + seats[0]
        ids.append(score)

        if score > S1:
            S1 = score

    mid = min(ids)
    for i in range(0, len(ids)):
        if i+mid not in ids:
            S2 = i+mid

  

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
