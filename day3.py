import itertools as it
import utils
ex1 = ['#...#',
'.....',
'.....',
'.....',
'#...#']

ex2 = ['.#..#',
'.....',
'.....',
'.#..#',
'.....']

ex3 = ['.....',
'.....',
'.##..',
'.##..'
'.....']

ex4 = ['#.###',
'.##.#',
'##.##',
'.#.#.',
'.##.#']

ex5 = ['#..#',
'.##.',
'.##.',
'#..#']

ex6 = ['#...#',
'.....',
'..#.#',
'.....',
'#.#.#']

ex7 = ['#...#..',
'.......',
'..#...#',
'.......',
'#...#..',
'.......',
'..#...#']

ex8 = ['.##..',
'.##.#',
'.....',
'#.##.',
'..##.']

ex9 = ['#.#.#',
'.....',
'#.#.#',
'.....',
'#.#.#']

ex10 = ['#####',
'#####',
'#####',
'#####',
'#####']

examples = {i: k for i, k in enumerate([ex1, ex2, ex3, ex4, 
                                        ex5, ex6, ex7, ex8, 
                                        ex9, ex10], start=1)}

test_values = {1: 1, 2: 1, 3: 1, 4: 1,
               5: 2, 6: 2, 7: 2, 8: 2,
               9: 5, 10: 30}

def get_coords(forest):
    g = it.chain.from_iterable([[(i,j) for j,x in enumerate(row) \
            if x == '#'] for i,row in enumerate(forest)])
    return list(g)

def get_coords2(forest):
    return [[(i,j) for j,x in enumerate(row) \
            if x == '#'] for i,row in enumerate(forest)]

def part1(forest):
    ctot = 0
    coords = get_coords2(forest)
    merged_coords = set(get_coords(forest))
    for i, trees in enumerate(coords):
        if len(trees) == 0:
            continue
        # go through combinations sharing the same x value (vertical
        # coordinate)
        for pt0, pt1 in it.combinations(trees, r=2):
            x0, y0 = pt0
            x1, y1 = pt1
            # now find other corners based on the tree pairs:
            d = y1 - y0
            other1 = (x0 + d, y0)
            other2 = (x1 + d, y1)

            if other1 in merged_coords:
                if other2 in merged_coords:
                    ctot += 1
    return ctot


r'''
Given a pair of trees (#), there are two possible pairs of tree positions
to make a non-aligned square:

..........
.....Q....
........Q.
..........
....#.....
.......#..
..........
...P......
......P...
..........

[maybe P and Q are reversed below...]
'''
def genPQ(xy0, xy1):
    x0, y0 = xy0
    x1, y1 = xy1
    dx = x1 - x0
    dy = y1 - y0
    P0 = (x0 + dy, y0 - dx)
    P1 = (x1 + dy, y1 - dx)
    yield (P0, P1)
    Q0 = (x0 - dy, y0 + dx)
    Q1 = (x1 - dy, y1 + dx)
    yield (Q0, Q1)

def part2(forest):
    all_coords = get_coords(forest)
    Scoords = set(all_coords)
    ctot = 0
    seen = set(())
    for x,y in it.combinations(get_coords(forest), r=2):
        # print(x,y)
        for pt1, pt2 in genPQ(x,y):
            if pt1 in Scoords and pt2 in Scoords:
                q = tuple(sorted((x,y,pt1,pt2)))
                if q in seen:
                    continue
                seen.add(q)
                # print('  ',tuple(sorted((x,y,pt1,pt2))))
                ctot += 1
    return ctot


if __name__ == '__main__':
    for i,x in examples.items():
        assert part1(x) == test_values[i]

    actual_forest = utils.readin(3)
    print('Part 1 value is', part1(actual_forest))
    print()
    print('Part 2 value is', part2(actual_forest))