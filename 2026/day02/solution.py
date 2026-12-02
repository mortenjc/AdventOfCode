#!/usr/local/bin/python3

import numpy as np
import sys
from collections import defaultdict
import math



def main(infile):
    S1 = 0
    S2 = 0

    seq= "roygbvroygbv"

    dist = {}
    SEEN = set()
    for i in range(len(seq)):
        for j in range(i+1, len(seq)):
            ss = seq[i] + seq[j]
            if ss in SEEN:
                continue
            SEEN.add(ss)
            dist[ss] = j - i
            #print(ss, dist[ss])


    #dist = {'ro':1, }


    with open(infile) as fin:
        lines = ((fin.read().strip()).split('\n'))

    prog = lines[0]

    pos = 0
    c1 = 'r'
    CTS = defaultdict(int)
    uniq = set()
    for i in prog:
        uniq.add(i)
        CTS[i] += 1
        ss = c1 + i
        pos += dist[ss]
        c1 = i
    S1 = pos

    print(CTS)
    print(uniq)

    seq2set = "rvbgyo"

    seq2 = ''
    for i in seq2set:
        if i in uniq:
            seq2 += i

    print(seq2)

    c1 = 'r'
    for i, c2 in enumerate(seq2):
        ss = c2 + c2
        print(ss, dist[ss], 'times', CTS[c2])
        S2 += dist[ss]*(CTS[c2]-1)
    S2 += 6
    for i in range(len(seq2)-1):
        ss = seq2[i] + seq2[i+1]
        print(ss, dist[ss])
        S2 += dist[ss]



    print(infile)
    print("------------- A -------------")
    print('S1 ', S1)
    print("------------- B -------------")
    print('S2 ', S2)
    print("-----------------------------")


if __name__ == "__main__":
    infile = sys.argv[1] if len(sys.argv) > 1 else 'test.txt'

    if infile == 'test.txt':
        pass
    else:
        pass

    main(infile)
    print()
    main('puzzle.txt')