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

    assert len(lines) == 1
    vals = lines[0].split(',')
    ivals = list(map(int, vals))

    print(f'length {len(vals)}')


# Opcode 3 takes a single integer as input and saves it to the 
# position given by its only parameter. For example, the instruction 
# 3,50 would take an input value and store it at address 50.
# Opcode 4 outputs the value of its only parameter. For example, 
# the instruction 4,50 would output the value at address 50.



    for part in [1,2]:
        ip = 0
        halt = False
        if part ==2:
            inp = 5
        else:
            inp = 1
        out = -1

        vals=ivals.copy()
        
        while not halt:
            ops = str(vals[ip])
            ops = '0'*(5-len(ops)) + ops
            opc = ops[-2:]
            _,b,c = ops[:-2]

            if opc == '99':
                halt = True
                print(f'{ip:02} HLT')
                continue


            if opc == '03':
                assert c == '0'
                iad = vals[ip+1]
                vals[iad] = inp
                print(f'{ip:02} IN   addr {iad} <- {vals[iad]}')
                ip += 2
                continue

            if opc == '04':
                oad = vals[ip+1]
                if c =='1':
                    out = oad
                else:
                    out = vals[oad]
                print(f'{ip:02} OUT oad {oad} -> {out}')
            
                ip += 2
                continue

            op1 = vals[ip+1]
            op2 = vals[ip+2]
            dst = vals[ip+3]
            
            if c=='0':
                op1 = vals[op1]
        
            if b=='0':
                op2 = vals[op2]

            if opc == '01': # add
                print(f'{ip:02} ADD  {op1=}, {op2=}, {dst=}')
                vals[dst] = op1 + op2
                ip += 4
                continue

            if opc == '02': # multiply
                print(f'{ip:02} MUL  {op1=}, {op2=}, {dst=}')
                vals[dst] = op1 * op2
                ip += 4
                continue

            if opc == '05': # jmp if true
                print(f'{ip:02} JPT  {op1=}, {op2=}')
                if op1 != 0:
                    ip = op2
                else:
                    ip += 3
                continue

            if opc == '06': # jmp if false
                print(f'{ip:02} JPF  {op1=}, {op2=}')
                if op1 == 0:
                    ip = op2
                else:
                    ip += 3
                continue

            if opc == '07': # less than
                print(f'{ip:02} LT   {op1=}, {op2=}, {dst=}')
                if op1 < op2:
                    vals[dst] = 1
                else:
                    vals[dst] = 0
                ip += 4
                continue

            if opc == '08': # equals
                print(f'{ip:02} EQ   {op1=}, {op2=}, {dst=}')
                if op1 == op2:
                    vals[dst] = 1
                else:

                    vals[dst] = 0
                ip += 4
                continue

            assert True == False

        if part ==1:
            S1 = out
        if part == 2:
            S2 = out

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
