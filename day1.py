import utils
from collections import Counter

if __name__ == '__main__':
    nums = utils.readin(1, cast='int')
   
    c = Counter()
    c.update(nums)

    print('Part 1 answer is',utils.prod([x[0] for x in c.most_common(3)]))
    print()
    print('Part 2 answer is',
          utils.prod([x[0] for x in sorted(c.items(),
                                           key = lambda z: z[1])[:3]]))
