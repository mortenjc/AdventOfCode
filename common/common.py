


def slnget(filename):
    if filename.endswith('.'):
        filename += 'txt'
    infile = filename[:-3] + 'sol'
    print(infile)
    try:
        with open(infile) as fin:
            lines = ((fin.read().strip()).split('\n'))
            Sol = list(map(int, lines[0].split()))
            assert len(Sol) == 2
            return Sol
    except:
        return [-1, -1]


def slncheck(S, E):
    if E == -1:
        return ''
    return ' - PASS' if S == E else f' - FAIL expected {E}'