#!/usr/local/bin/python3

import numpy as np
import sys
sys.path.append('../..')
from collections import defaultdict
from collections import deque
from collections import Counter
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

    slines = sorted(lines)

    D = defaultdict(list)
    state = 0 # 0 init, 1 guard assigned, 2 sleep, 3 awake
    stsl = -1
    guard = ''
    for line in slines:
        istate = state
        print(f'{line} - {state}')
        toks = line.split()
        hh = int(toks[1][:2])
        mm = int(toks[1][3:5])
        if 'begins' in line:
            assert state == 0 or state == 1 or state == 3
            guard = toks[3][1:]
            print('guard', guard)
            state = 1
        elif 'asleep' in line:
            stsl = mm
            assert state == 1 or state == 3
            state = 2
        elif 'wakes' in line:
            assert state == 2
            state = 3
            print(f'guard {guard} slept from {stsl} to {mm}')
            D[guard] += [x for x in range(stsl, mm)]
        print(f'new state {state}')

    sleeps = -1
    best = ''
    for guard in D:
        if len(D[guard]) > sleeps:
            sleeps = len(D[guard])
            best = guard
    print(best, sleeps)
    cnt = Counter(D[best])
    print(cnt)
    maxval = max(cnt[x] for x in cnt)
    res = [x for x in cnt if cnt[x] == maxval]
    print(f'guard {best} sleeps {sleeps}, minute {res[0]}')
    S1 = res[0] * int(best)

    g = ''
    k = ''
    s = 0
    for guard in D:
        cnt = Counter(D[guard])
        maxkey = max(cnt, key=cnt.get)
        maxval = cnt[maxkey]
        if maxval > s:
            res = max(cnt, key=cnt.get)
            s = maxval
            g = guard
            k = maxkey
        print(f'guard {guard}, maxkey {res}, maxval {maxval} ')
    print(g,s, k)
    S2 = int(g)*int(k)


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
