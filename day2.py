from collections import Counter
import itertools as it
import utils

r'''Set up distances'''
rbow = 'roygbv'
lkup = {x: i for i,x in enumerate(rbow)}

def d(a, b):
    '''Distance between two colours'''
    x = (lkup[b] - lkup[a]) % 6
    if x == 0:
        return 6
    return x

def td(instructions):
    '''Total distance travelled in a set of instructions'''
    ctot = 0
    for xy in it.pairwise(list('r' + instructions)):
        ctot += d(*xy)
    return ctot

def getmax(instructions, VERBOSE=False):
    '''Search through all unique permutations and return 
    maximal ordering'''
    lgst = 0
    lgstx = []
    seen = set(())
    for x in it.permutations(list(instructions)):
        if x in seen:
            continue
        seen.add(x)
        fx = td(''.join(x))
        if fx == lgst:
            lgstx.append(''.join(x))
        elif fx > lgst:
            lgstx = [''.join(x)]
            lgst = fx
        else:
            pass
            
        if VERBOSE: print(x, td(''.join(x)))
    return lgst, lgstx

r'''
It looks like largest the maximal rearrangement always groups like colours.
This makes sense as moving from/to the same colour is always 6 moves.

Then it suffices to consider the arrangement of colour groups. For a given 
colour, the furthest to another colour is the preceding colour in "roygbv", 
e.g. b -> g. But it depends on what colours are present.

So we can use the inefficient function getmax on unique colours present in a
given set of instructions and then multiply the count from the instruction
set.
'''


def maximise(instructions, VERBOSE = False):
    c = Counter(instructions)

    _, ordering = getmax(''.join(c.keys()))
    if VERBOSE:
        print(ordering)

    zmaxed = ''.join([col*c[col] for \
                      col in ordering[0]])
    return td(zmaxed)


if __name__ == '__main__':

    part1_test_examples = {'obbvb': 16,
                     'roygbv': 11,
                     'vbgyor': 30,
                     'v'*6: 35}

    for test, testval in part1_test_examples.items():
        assert td(test) == testval

    print("Day 1 answer is", td(utils.readin(2)[0]))

    part2_test_examples = {'rrbbyy': 32,
                           'vrvbvg': 33,
                           'groovyyoyo': 55,
                           'roygbv'*3: 103}
    for test, testval in part2_test_examples.items():
        assert maximise(test) == testval

    print("Day 2 answer is", 
          maximise(utils.readin(2)[0]))
