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

    vars = {}
    Q = deque()
    for line in lines:
        Q.append(line)

    blen = len(Q)
    while Q:
        line = Q.popleft()

        if S1 != 0:
            break

        if 'Xx' in vars:
            print(vars['Xx'])
        if 'WGDx' in vars:
                print(vars['WGDx'])

        if 'is at' in line:
            V,_,_,NS = line.split()
            x,y = NS.split(',')
            vars[V+'x']=int(x)
            vars[V+'y']=int(y)
        elif 'from' in line:
            V,_,NS,_,S = line.split()
            Vx,Vy = V+'x', V+'y'
            Sx,Sy = S+'x', S+'y'
            dx,dy = NS.split(',')
            dx = int(dx)
            dy = int(dy)
            assert not (Sx in vars and Vx in vars)
            if Sx in vars:
                vars[Vx] = vars[Sx]+dx
                vars[Vy] = vars[Sy]+dy
            elif Vx in vars:
                vars[Sx] = vars[Vx]-dx
                vars[Sy] = vars[Vy]-dy
            else:
                #print('try again later')
                Q.append(line)
        elif 'between' in line:
            V,_,_,A,_,B = line.split()
            Vx, Vy =V+'x' , V+'y'
            Ax, Ay =A+'x' , A+'y'
            Bx, By =B+'x' , B+'y'
            # if Vx == 'WGDx':
            #     print(line)
            if Ax in vars and Bx in vars:
                vars[Vx] = (vars[Ax]+vars[Bx])//2
                vars[Vy] = (vars[Ay]+vars[By])//2
                if Vx == 'SHOVELx':
                    S1 = f'{vars[Vx]},{vars[Vy]}'
                    print(S1)
            elif Vx in vars and Bx in vars:
                print('**', line)
                vars[Ax] = 2*vars[Vx]-vars[Bx]
                vars[Ay] = 2*vars[Vy]-vars[By]
            elif Vx in vars and Ax in vars:
                print('**', line)
                vars[Bx] = 2*vars[Vx]-vars[Ax]
                vars[By] = 2*vars[Vy]-vars[Ay]
            else:
                #print('try again later')
                Q.append(line)
        else:
            assert True == False


    xv = [vars[x] for x in vars if 'x' in x]
    yv = [vars[x] for x in vars if 'y' in x]
    plt.scatter(xv,yv)
    plt.show()
    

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
