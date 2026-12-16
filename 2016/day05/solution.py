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

   
    with open(infile) as fin:
        lines = ((fin.read().strip()).split('\n'))


    assert len(lines) == 1
    line = lines[0]
    i = 0
    done = False
    S1 = ''
    while not done:
        s = line + str(i)
        res = hashlib.md5(s.encode())
        if all([x == '0' for x in res.hexdigest()[:5]]):
            ch = res.hexdigest()[5]
            #print(i, res.hexdigest(),ch)
            S1 += ch
            print(S1)
            if len(S1) == 8:
                done = True
                break
        i+= 1

    S2 = ['' for x in range(8)]
    cnt = 0
    done = False
    i = 0
    while not done:
        s = line + str(i)
        res = hashlib.md5(s.encode())
        if all([x == '0' for x in res.hexdigest()[:5]]):
            pos = res.hexdigest()[5]
            ch = res.hexdigest()[6]
            #print('candidate:')
            #print('   ', i, res.hexdigest(), pos, ch)
            
            if not pos in '01234567':
                i += 1
                continue
            pos = int(pos)
            if S2[pos] == '':
                S2[pos] = ch
                print(S2)
                cnt += 1
            if cnt == 8:
                done = True
                break
        i += 1 
        
    S2 = ''.join(S2)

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
