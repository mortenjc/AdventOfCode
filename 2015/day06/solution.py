#!/usr/local/bin/python3

# import numpy as np
import sys
sys.path.append('../..')
# from collections import defaultdict
# from collections import deque
# import math
import common.common as common
# import matplotlib.pyplot as plt
# import hashlib



def main(infile, Solution=[-1, -1]):
    S1 = 0
    S2 = 0

    E1 = Solution[0]
    E2 = Solution[1]

   
    with open(infile) as fin:
        lines = ((fin.read().strip()).split('\n'))


    def getrng(line, i1, i2):
        toks = line.split()
        a,b = toks[i1], toks[i2]
        x1,y1 = a.split(',')
        x2,y2 = b.split(',')
        return list(map(int, [x1, y1, x2, y2]))



    L = [[0 for x in range(1000)] for y in range(1000)]
    L2 = [[0 for x in range(1000)] for y in range(1000)]
    for line in lines:

        toggle = False
        on = False
        off = False
       
        if 'toggle' in line:
           x1, y1, x2, y2 = getrng(line, 1, 3)
           toggle = True
        elif 'turn off' in line:
            x1, y1, x2, y2 = getrng(line, 2, 4)
            off = True
        elif 'turn on' in line:
            x1, y1, x2, y2 = getrng(line, 2, 4)
            on = True
        else:
            assert True == False

        for y in range(y1, y2+1):
            for x in range(x1, x2+1):
                if on:
                    L[y][x] = 1
                    L2[y][x] += 1
                elif off:
                    L[y][x] = 0
                    L2[y][x] = max(0, L2[y][x]-1)
                elif toggle:
                    L[y][x] ^= 1
                    L2[y][x] += 2
                else:
                    assert True == False

    for y in range(1000):
        for x in range(1000):
            S1 += L[y][x]
            S2 += L2[y][x]
      
    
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
