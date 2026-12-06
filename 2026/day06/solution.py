#!/usr/local/bin/python3

import numpy as np
import sys
sys.path.append('../..')
from collections import defaultdict
from collections import deque
import math
import common.common as common


def func(s, CON):
    Q = deque()
    Q.append((0, s))
    D = {}
    while Q:
        d, x = Q.popleft()
        if x in D:
            continue
        D[x] = d
        for nx in CON[x]:
            Q.append((d+1, nx))
    return D



def main(infile, Solution=[-1, -1]):
    S1 = 0
    S2 = 0

    E1 = Solution[0]
    E2 = Solution[1]
   
    with open(infile) as fin:
        lines = ((fin.read().strip()).split('\n'))

    CON = defaultdict(set)
    for line in lines:
        A, rest = line.split('-')
        Bs = rest.split(',')
        for b in Bs:
            #print(A, b)
            CON[A].add(b)
            CON[b].add(A)


    Ds = []
    for x, ys in CON.items():
        if len(CON[x]) == 2:
            Ds.append(func(x,CON))

    for x in CON:
        if all([Ds[0][x] == DD[x] for DD in Ds]):
            S1 = int(x)


        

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
