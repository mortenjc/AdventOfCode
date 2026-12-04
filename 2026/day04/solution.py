#!/usr/local/bin/python3

import numpy as np
import sys
sys.path.append('../..')
from collections import defaultdict
import math
import common.common as common


def minlen(bc):
    for l in range(1, len(bc)+1):
        S = {}
        good = True
        for i, c in enumerate(bc):
            if c == '?':
                continue
            a = i % l
            if a in S and S[a] != c:
                good = False
                break
            S[a] = c
        if good:
            return l
    assert True == False


def main(infile, Solution=[-1, -1]):
    S1 = 0
    S2 = 0

    E1 = Solution[0]
    E2 = Solution[1]
   
    with open(infile) as fin:
        lines = ((fin.read().strip()).split('\n'))

    for bc in lines:
        S1 += minlen(bc)

    S2 = minlen(''.join(lines))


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
