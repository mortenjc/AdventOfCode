#!/usr/local/bin/python3

import numpy as np
import sys
from collections import defaultdict
import math


infile = sys.argv[1] if len(sys.argv) > 1 else 'test.txt'
print("<<{}>>".format(infile))

if infile == 'test.txt':
    pass
else:
    pass

S1 = 0
S2 = 0

with open(infile) as fin:
    lines = ((fin.read().strip()).split('\n'))

D = defaultdict(int)

for line in lines:
    print(line)
    assert len(line) <= 3
    n = int(line)
    D[n] += 1

res = list(reversed(sorted([D[x] for x in D])))
print(res[:3])
cutoff = res[2]
keys = [k for k in D if D[k] >= cutoff]
S1 = math.prod(keys)

print()
print(res[-5:])
cutoff = res[-3]
print('cutoff', cutoff)
keys = [k for k in D if D[k] <= cutoff]
print(keys)
S2 = math.prod(keys)



print("------------- A -------------")
print('S1 ', S1)
print("------------- B -------------")
print('S2 ', S2)
print("-----------------------------")
