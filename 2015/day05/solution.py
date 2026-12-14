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


    for line in lines:
        l = len(line)
        V = []
        double = False
        forbidden = False
        for i in range(l):
            if line[i] in 'aeiou':
                V.append(line[i])
            if i < l-1:
                if line[i] == line[i+1]:
                    double = True
        if any([x in line for x in ['ab', 'cd', 'pq', 'xy']]):
            forbidden = True
        if not forbidden and double and len(V) >= 3:
            S1 += 1


    for line in lines:
        l = len(line)
        i = 0
        repeat = False
        pair = False
        while i < l-1:
            ch = line[i:i+2]
            if ch in line[i+2:]:
                repeat = True
            i += 1
        for i in range(l-2):
            c1 = line[i]
            c2 = line[i+1]
            c3 = line[i+2]
            if c1 == c3 and c1 != c2:
                pair = True

        if pair and repeat:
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
