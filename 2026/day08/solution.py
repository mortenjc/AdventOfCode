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

    _,seed=lines[0].split(': ')
    oseed = seed
    _,_,st = lines[1].split()
    st=int(st)
    _,_,l=lines[2].split()
    l=int(l)

    ed = st+l

    cl=len(seed)
    i = 1
    while cl < ed:
        idx = i - 1

        b = seed[idx:idx+i]
        b = b[::-1]
        c = seed + b
        # print(i, idx, seed, b)
        # print(c)
        cl += i
        i+=1
        seed = c
    # print(seed, cl)

    S1 = seed[st-1:st+l-1]

    # for i in range(1,6):
    #     print(f'{i=}, {1+i*(i-1)//2}')

    # print()
    # for n in range(1, 21):
    #     print(f'{n=}, i={round(math.sqrt(2*n-1))}')

    seed = oseed
    l = len(seed)
    #s = st + 100000000000000
    print('-------------')
    print('seed', seed, 'len', l)


    def getN(n):
        if n < l:
            print(seed[n])
            return seed[n-1]
        i = round(math.sqrt(2*(n - l + 1)))
        
        x = n - l - i*(i-1)//2
        start = i*(i-1)//2 + 1 
        print(f'{n=}, {i=}, {start=}, {x=}')
        newn =  (i-1)*(i-2)//2 + 1 - x
        print(f'{newn=}')
        res = getN(newn)
        return res
        

    # abcde
    # assert getN(0) == 'a'
    # assert getN(1) == 'b'
    # assert getN(2) == 'c'
    # assert getN(3) == 'd'
    # assert getN(4) == 'e'
    # assert getN(5) == 'a'
    for n in range(5,20):
        getN(n)
   
        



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
