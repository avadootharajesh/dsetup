# python mdoules info

# sys
import sys
def sysModule():
    
    sys.stdin.read(n=-1) # all input
    sys.stdin.readline() # need to strip for \n
    sys.stdin.readlines() # multi line read [line1\n, line2\n, ...] // alternative: sys.stdin.read().splitlines() -> no \n
    
    sys.stdout.write("") # print
    
    sys.argv # arguments passed at python file.py x1 x2
    
    k = 0
    sys.exit(k) # k = 0 : success, k = 1 : failure
    
    from copy import copy, deepcopy
    import datetime
    # datetime.timedelta()
    
# general
def generalModule():
    
    abs(-10.8) # 10.8
    a, b = divmod(10, 3) # quotient, modulo
    a = pow(a, 3)
    b = pow(a, 3, 2) # base, exp, mod
    
    b = round(b, 2) # round to 2 decimal points
    l = []
    
    max(l)
    min(l)
    sum(l)
    
    int(l)
    float(l)
    bool(l)
    str(l)
    list(l)
    set(l) # add, remove, discard, pop, clear, copy, union |, intersection &, difference -, symmetric_difference ^, update(s2) : with elements of s2
    # set :: intersection_update(s2) -> only commons, difference_update(s2) -> no s2 elements of s2 in s1
    # symmetric_difference_update(s2) -> only not common ones, issubset(s2), issuperset(s2), isdisjoint(s2)
    
    int(a, base=2) # base = 2 / 8 / 16 / 10
    bin(a) # 0b0000
    hex(a) # 0xff
    oct(a) # 0o10
    format(10, "b") # b -> to binary, o, x, X
    bin(a)[2:].zfill(32) # 32 bit representation, no 0b
    format(10, "032b") # 32 bit without 0b
    
    len(l)
    sorted(l, key=lambda x: x[1], reverse=False)
    reversed(l)
    
    any(l)
    all(l)
    
    enumerate(l) # index, value
    zip(l, l) # (l1-1, l2-1) (l1-2, l2-2), ...
    
    #.upper/ .lower/ ...
    
# math
import math
def mathModule():
    
    math.ceil(0.2) # 1
    math.floor(0.2) # 0
    math.fabs(-3.2) # 3.2
    math.factorial(0) # 1
    math.gcd(12, 13) # 1
    math.lcm(10, 15) # 30
    math.sqrt(8) # float sqrt
    math.isqrt(8) # floor(sqrt())
    math.modf(4.5) # fraction as tuple (0.5, 4.0)
    
    math.exp(2) # exp of 2
    math.log(10, 2) # x, base
    math.log2(2)
    math.log10(3)
    
    math.exp2(10) # 2^x
    math.expm1(10) # (e^x) - 1
    math.log1p(10) # ln(1+x)
    
    math.pi
    math.e
    math.tau
    math.inf
    math.nan
    


# statistics
import statistics
def statisticsModule():
    
    l = []
    statistics.mean(l)
    statistics.median(l)
    statistics.median_low(l) # if even
    statistics.median_high(l) # if even
    statistics.mode(l) # 1 mode even if 2
    statistics.multimode(l) # all modes
    statistics.median_grouped(l, interval=1)
    
    statistics.variance(l) # sample variance
    statistics.pvariance(l) # population variance
    statistics.stdev(l)
    statistics.pstdev(l)
    
    statistics.harmonic_mean(l) # inverse of arithmetic mean
    statistics.geometric_mean(l) # multiplicative avg
    
# random
import random
def randomModule():
    
    random.random() # 0-1
    random.uniform(0, 1) # float between a-b
    random.randint(10, 20) # int : a <= int <= b
    random.randrange(10, 20, 2) # 1 element from given range
    random.choice(['A', 'B']) # 1 element from list
    random.choices(["A", "B"], weights=None, k = 2) # k - list randomly selected array
    random.sample(["A", "B", "C"], k=2) # k size list + unique elements
    
    random.shuffle(["A", "B", "C"])
    
# itertools
import itertools
def itertoolsModule():
    
    counter = itertools.count(1, 2) # start, step : infinite counter
    for i in range(5): print(next(counter))
    cycle = itertools.cycle([1, 2, 3]) # next -> 1, 2, 3, 1, 2, 3, ...
    itertools.repeat(2, 4) # x, times :: list ? times = None -> generates infinitely
    
    itertools.permutations([1, 2, 3], 2) # all 2 sized permutations; default all
    itertools.combinations([1, 2, 3,], 2) # all 2 sized combinations
    itertools.combinations_with_replacement([1, 2, 3], 2) # (1, 1), (1, 2), (1, 3), (2, 1), ...
    
    itertools.product([1, 2], ['a', 'b'], repeat=1) # cartesian prod :: (1, a), (1, b), (2, a), (2, b)
    itertools.chain([1, 2], [3, 4], [5, 6]) # all arrays to 1 array
    
    import operator # add, sub, mul, min, max, truediv
    # func = lambda x, y : ...
    itertools.accumulate([1, 2, 3], func=operator.add, initial=0) # same like reduce
    
# functools
import functools
def functoolsModule():
    
    @functools.lru_cache(maxsize=None) # infinite space cache, maxsize = 10, size cache
    def fun(params):
        pass
    # remembers : call -> result
    @functools.cache # default infinite cache
    def cmpFunction(params):
        pass
    
    function = "sample function"
    sequemce = [1, 2, 3]
    initial = 0
    functools.reduce(function, sequemce, initial)
    functools.cmp_to_key(cmpFunction) # cmpFunction(a, b) # used in .sort, sorted
    
# collections
import collections
def collectionsModule():
    
    collections.Counter([...]) # freq map :: key = freq
    collections.defaultdict(int) # dd :: key : 0
    collections.deque() # popleft, appendleft, append, pop
    collections.OrderedDict() # stores in order of insertion
    
    collections.ChainMap(dict1, dict2) # merge 2 dicts, take high priority of dict 1
    
    from queue import Queue # put, get() -> pop only, 
    from queue import LifoQueue # implements stack, 
    from queue import PriorityQueue # min heap , put, get()
    from queue import SimpleQueue # put, get
    # all these, we cannt access elements directly
    # ls = list(q.queue), only then can we access
    
    
# heapq
import heapq
def heapqModule():
    
    l = []
    heapq.heappush(l, 10)
    heapq.heappop(l)
    
    heapq.heappushpop(l, 10) # push, then pop
    heapq.heapreplace(l, 10) # pop, then push
    
    heapq.heapify(l) # heapify
    heapq.nlargest(2, l, keyFunction = None)
    heapq.nsmallest(2, l, keyFunction = None)
    
    heapq._heapify_max(l) # generates max heap
    heapq.merge(l, l, l) # merges k sorted lists and returns generator, not list
    
# bisect
import bisect
def bisectModule():
    
    # [1, 3, 3, 3, 7, 9]
    # left 3 : give 1
    # right 3 : give 4
    
    # [10, 20, 30, 40, 50]
    # left / right 25 : 2
    # left / right 9 : 0
    # left / right 90 : 5 
    
    # []
    # left / right n : 0
    
    # [1]
    # left 1 : 0 / right 1 : 1
    # left / right 2 : 1
    # left / right 0 : 0
    
    
    l = []
    bisect.bisect_left(l, 10)
    bisect.bisect_right(l, 10)
    bisect.bisect(l, 10) # bisect_right
    bisect.insort(l, 10) # insort_right
    
    bisect.insort_left(l, 10) # O(n)
    bisect.insort_right(l, 10) # O(n)
    

    





