def prod(alist):
    from functools import reduce
    return reduce(lambda x, y: x*y, alist)