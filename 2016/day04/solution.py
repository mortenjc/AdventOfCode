#!/usr/local/bin/python3

import numpy as np
import sys
sys.path.append('../..')
from collections import defaultdict
from collections import deque
import math
import common.common as common
import matplotlib.pyplot as plt



def rotate(ch, n):
    if ch == '-':
        return ' '
    a = ord(ch)
    if 97 <= a <= 122:
        a = ((a-97) + n)%26 + 97
        return chr(a)
    return ch

assert rotate('a', 1) == 'b'
assert rotate('a', 26) == 'a'
assert rotate('a', 27) == 'b'



def getstat(r):
    freq = defaultdict(int)
    for s in r:
        for c in s:
            freq[c] += 1
    #print(freq)
    return freq


def makecksum(freq):
    res = ''
    a = max(freq.values())
    for i in range(a,0,-1):
        tmp = [x for x in freq if freq[x] == i]
        if len(tmp):
            x = ''.join(sorted(tmp))
            res += x
    #print(res)
    return res[:5]

def decrypt(line, n):
    res = ''
    for c in line:
        res += rotate(c, n)
    return res


def main(infile, Solution=[-1, -1]):
    S1 = 0
    S2 = 0

    E1 = Solution[0]
    E2 = Solution[1]

   
    with open(infile) as fin:
        lines = ((fin.read().strip()).split('\n'))

    for line in lines:
        l = line.split('-')
        sec,cksum = l[-1].split('[')
        sec = int(sec)
        cksum = cksum[:-1]
        res = makecksum(getstat(l[:-1]))
        if res == cksum:
            room = decrypt(line[:-7], sec)
            if 'northpole' in room:
                print(room)
                S2 = sec
            S1 += sec
  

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
