#!/usr/local/bin/python3

import numpy as np
import sys
from collections import defaultdict
import math



def main(infile):
    S1 = 0
    S2 = 0

    with open(infile) as fin:
        lines = ((fin.read().strip()).split('\n'))

    D = defaultdict(int)

    for line in lines:
        n = int(line)
        D[n] += 1

    res = list(reversed(sorted([D[x] for x in D])))
    cutoff = res[2]
    keys = [k for k in D if D[k] >= cutoff]
    S1 = math.prod(keys)

    cutoff = res[-3]
    keys = [k for k in D if D[k] <= cutoff]
    S2 = math.prod(keys)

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

    main('test.txt')
    print()
    main('puzzle.txt')