def prod(alist):
    from functools import reduce
    return reduce(lambda x, y: x*y, alist)

def readin(dayno, cast = None):
    filename = f'input/day{dayno}.txt'
    if cast is None:
        cast = lambda z: z
    elif cast == 'int':
        cast = lambda z: int(z)
    else:
        raise NotImplementedError
    
    result = []
    with open(filename,'r') as fid:
        for line in fid.readlines():
            result.append(cast(line.strip()))
    return result