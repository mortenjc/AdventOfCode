#!/usr/local/bin/python3

import numpy as np
import sys
sys.path.append('../..')
from collections import defaultdict
import math
import common.common as common
from itertools import combinations_with_replacement
import itertools


def docmd(val, cmd):
    if cmd == '[bksp]':
        if len(val) >= 2:
            return val[:-1]
        else:
            return val
    if cmd == '[oct]':
        return str(oct(int(val)))[2:]
    if len(cmd) == 3:
        A = cmd[1]
        if val == '0':
            return A
        else:
            return val + A
    if len(cmd) == 4:
        N = int(cmd[2])
        if cmd[1] == '*':
            return str(int(val)*N)
        elif cmd[1] == '/':
            return str(int(val)//N)
    if len(cmd) == 6 and cmd[2:4] == '->':
        A = cmd[1]
        B = cmd[4]
        return val.replace(A, B)


def main(infile, Solution=[-1, -1]):
    S1 = 0
    S2 = 0

    E1 = Solution[0]
    E2 = Solution[1]
   
    with open(infile) as fin:
        lines = ((fin.read().strip()).split('\n'))

    cmds = lines[0].split(' ')
    SEEN = set()

    for i in cmds:
        for j in cmds:
            for k in cmds:
                #print(i, j, k)
   
                val = '0'
                for cmd in [i, j, k]:
                    val = docmd(val, cmd)
                if val in SEEN:
                    continue
                SEEN.add(val)
                #print(f'{val:3} {" ".join(cmd)}')
                S1 += int(val)
    

    Q = [('0', x) for x in cmds]

    SEEN = set()
    while Q:
        val, cmd = Q.pop(0)
        val = docmd(val, cmd)
        if val in SEEN or int(val) > 9999:
            continue
        SEEN.add(val)
        S2 += int(val)
        for c in cmds:
            Q.append((val, c))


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
