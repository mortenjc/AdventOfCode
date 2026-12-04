


def slnget(filename):
    assert filename[-3:] == 'txt'
    infile = filename[:-3] + 'sol'
    print(infile)
    try:
        with open(infile) as fin:
            lines = ((fin.read().strip()).split('\n'))
            assert len(lines) == 1
            return list(map(int, lines[0].split()))
    except:
        return [-1, -1]


def slncheck(S, E):
    if E == -1:
        return ''
    return ' - PASS' if S == E else f' - FAIL expected {E}'