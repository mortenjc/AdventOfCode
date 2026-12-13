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


    for line in lines:
        toks = line.split()
        C = defaultdict(int)
        D = defaultdict(int)
        for tok in toks:
            stok = ''.join(sorted(tok))
            D[stok] +=1
        print(C)
        print(D)
        if all([C[x] == 1 for x in C]):
            S1 += 1
            if all([D[x] == 1 for x in D]):
                S2 += 1
   
    
  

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
