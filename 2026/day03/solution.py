#!/usr/local/bin/python3

import numpy as np
import sys
from collections import defaultdict
import math


def check(S, E):
    if E == -1:
        return ''
    return ' - PASS' if S == E else ' - FAIL'


def main(infile, Solution=[-1, -1]):
    S1 = 0
    S2 = 0
    E1 = Solution[0]
    E2 = Solution[1]

    with open(infile) as fin:
        lines = ((fin.read().strip()).split('\n'))

    print(infile)
    print("------------- A -------------")
    print('S1 ', S1, check(S1, E1))
    print("------------- B -------------")
    print('S2 ', S2, check(S2, E2))
    print("-----------------------------")


if __name__ == "__main__":
    infile = sys.argv[1] if len(sys.argv) > 1 else 'test.txt'

    if infile == 'test.txt':
        pass
    else:
        pass

    main(infile, [0, 1])
    print()
    main('puzzle.txt')