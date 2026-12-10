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

    dirs = {'U':(0,1), 'D':(0,-1), 'L':(-1,0), 'R':(1,0)}
   
    with open(infile) as fin:
        lines = ((fin.read().strip()).split('\n'))

    L = [set(), set()]
    D = [{}, {}]
    for i, line in enumerate(lines):
        x,y = 0,0
        steps = 0
        insts = line.split(',')
        for inst in insts:
            d, dst = inst[0], int(inst[1:])
            dx, dy = dirs[d]
            for _ in range(dst):
                steps += 1
                x, y = x+dx, y+dy
                D[i][(x,y)] = steps
                L[i].add((x,y))

    isect = L[0]&L[1]
    S1 = min([abs(x) + abs(y) for x,y in isect])            
    S2 = min([D[0][(x,y)] + D[1][(x,y)] for x,y in isect])
    

   
    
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
