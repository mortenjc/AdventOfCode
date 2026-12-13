#!/usr/local/bin/python3

import numpy as np
import sys
sys.path.append('../..')
from collections import defaultdict
from collections import deque
import math
import common.common as common
import matplotlib.pyplot as plt




def ops(l, r, op):
    if op == '-':
        return l - r
    if op == '+':
        return l + r
    assert True == False


def main(infile, Solution=[-1, -1]):
    S1 = 0
    S2 = 0

    E1 = Solution[0]
    E2 = Solution[1]
   
    with open(infile) as fin:
        lines = ((fin.read().strip()).split('\n'))



    acc = 2026
    for line in lines:
    #print(line)
        rs = None
        if 'if' in line:
            ls, rs = line.split('if')
        else:
            ls = line

        tok = ls.split()
        assert tok[0] == 'acc'
    
        l = eval(tok[2])
        r = eval(tok[4])
        op = tok[3]

        #print(f'{acc=}, {l=}, {r=}, {op=}, {rs=}')
        assert op in ['+', '-']

        if rs == None:
            acc = ops(l,r,op)
            continue
        if eval(rs):
            acc = ops(l,r,op)
      
    S1 = acc
   
   
    
  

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
