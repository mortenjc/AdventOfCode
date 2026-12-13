#!/usr/local/bin/python3

import numpy as np
import sys
sys.path.append('../..')
from collections import defaultdict
from collections import deque
import math
import common.common as common
import matplotlib.pyplot as plt


def isgood(istr):
    multiple = False
    double_digit = False
    digit_count = 1 
    prev_ch = '0'
	
    for ch in istr:
        if ch < prev_ch:
            return False, False
        
        if ch == prev_ch:
            digit_count += 1
        else:
            if digit_count == 2:
                double_digit = True
            if digit_count >= 2:
                multiple = True
            digit_count = 1
            prev_ch = ch

    if  digit_count == 2:
        double_digit = True
    if  digit_count >= 2:
        multiple = True

    return  multiple, double_digit  



r1, r2 = isgood('223450')
assert not r1
r1, r2 = isgood('123789')
assert not r1

r1, r2 = isgood('112233')
assert r2
r1, r2 = isgood('123444')
assert not r2
r1, r2 = isgood('111122')
assert r2

    

def main(infile, Solution=[-1, -1]):
    S1 = 0
    S2 = 0

    E1 = Solution[0]
    E2 = Solution[1]
   
    # with open(infile) as fin:
    #     lines = ((fin.read().strip()).split('\n'))

    start, end = 109165,576723
    for n in range(start,end+1):
        istr = str(n)
        r1, r2 = isgood(istr)
        if r1:
            S1 += 1
        if r1 and r2:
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
