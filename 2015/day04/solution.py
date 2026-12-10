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

    dirs = {'U':(0,1), 'D':(0,-1), 'L':(-1,0), 'R':(1,0)}
   
    with open(infile) as fin:
        lines = ((fin.read().strip()).split('\n'))

    assert len(lines) == 1
    line = lines[0]
    i = 0
    while True:
        s = line + str(i)
        res = hashlib.md5(s.encode())
        if all([x == '0' for x in res.hexdigest()[:5]]):
            print(i, res.hexdigest())
            break
        i+= 1
    S1 = i

    i = 0
    while True:
        s = line + str(i)
        res = hashlib.md5(s.encode())
        if all([x == '0' for x in res.hexdigest()[:6]]):
            print(i, res.hexdigest())
            break
        i+= 1
    S2 = i

    
    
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
