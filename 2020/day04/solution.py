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
        pps = ((fin.read().strip()).split('\n\n'))

    cnt = 0
    for pp in pps:
        D = {}
        cnt += 1
        print(cnt)
        lines=pp.split('\n')
        for line in lines:
            toks = line.split()
            for tok in toks:
                field,val = tok.split(':')
                D[field] = val
        if not (len(D) == 8 or (len(D) == 7 and 'cid' not in D)):
            continue

        S1 += 1
        #print(D)

        if len(D['byr']) != 4 or not (1920<= int(D['byr']) <=2002):
            print('err byr',D['byr'])
            continue
        if len(D['iyr']) != 4 or not (2010<= int(D['iyr']) <=2020):
            print('err iyr',D['iyr'])
            continue
        if len(D['eyr']) != 4 or not (2020<= int(D['eyr']) <=2030):
            print('err eyr',D['eyr'])
            continue
        h = D['hgt'][-2:]
        if not D['hgt'][-2:] in ['in', 'cm']:
            print('error hgt unit', D['hgt'], h)
            continue
        if D['hgt'][-2:] == 'cm':
            if not (150 <= int(D['hgt'][:-2]) <= 193):
                print('error hgt cm', D['hgt'])
                continue
        if D['hgt'][-2:] == 'in':
            if not (59 <= int(D['hgt'][:-2]) <= 76):
                print('error hgt in', D['hgt'])
                continue
        if not (D['ecl'] in ['amb', 'blu', 'brn', 'gry', 'grn', 'hzl', 'oth']):
            print('err ecl', D['ecl'])
            continue
        if not (len(D['pid']) == 9 and all([x in '0123456789' for x in D['pid']])):
            print('err pid', D['pid'])
            continue
        if not (len(D['hcl']) == 7 and D['hcl'][0] == '#' and all([x in '0123456789' or x in 'abcdef' for x in D['hcl'][1:]])):
            print('err hcl', D['hcl'])
            continue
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
