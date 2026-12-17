'''
For coding interviews, Python's built-in functions and standard library helpers let you write clean, bug-free code fast. Just like zip(),
the most useful interview helpers are enumerate(), collections.Counter, collections.defaultdict, heapq, and bisect.

Here is a breakdown of the essential Python functions and modules to keep in your toolkit, organized by what problem they solve.

1. Iteration & Sequence Helpers (Built-ins)

• enumerate(iterable, start=0): Gives you both the index and the value while looping. It replaces messy for i in range(len(arr)): loops and prevents off-by-one errors.python
for i, val in enumerate(["a", "b", "c"]):
    print(i, val)  # 0 a, 1 b, 2 c

    
• zip(*matrix) (Matrix Transpose Trick): Beyond pairing lists, unpacking a 2D grid with zip(*matrix) instantly transposes rows into columns—a lifesaver for 2D array and matrix rotation problems.python
matrix = [[1, 2, 3], [4, 5, 6]]
cols = list(zip(*matrix))  # [(1, 4), (2, 5), (3, 6)]


• any(iterable) and all(iterable): Cleanly checks if at least one item (any) or every item (all) in a condition is True. They short-circuit immediately, saving time.python
has_negative = any(x < 0 for x in nums)
all_positive = all(x > 0 for x in nums)


• sorted(iterable, key=...): Unlike .sort(), sorted() works on any iterable (strings, sets, tuples) and returns a new list without mutating the original. Use the key parameter with a lambda to sort custom objects or intervals.python
intervals = [[1, 4], [0, 2], [3, 5]]
# Sort by end time, then start time
intervals.sort(key=lambda x: (x[1], x[0]))


2. Hashmap & Counting Shortcuts (collections)

• collections.Counter(iterable): Counts element frequencies in O(N) time with one line. It also supports .most_common(k) for "Top K" problems and dictionary math (like subtracting two Counters to check anagrams).python
from collections import Counter
counts = Counter("abracadabra")  # {'a': 5, 'b': 2, 'r': 2, 'c': 1, 'd': 1}

• collections.defaultdict(type): Eliminates if key not in dict: checks when building adjacency lists for graphs or grouping items.python

from collections import defaultdict
graph = defaultdict(list)
graph["A"].append("B")  # No KeyError!


3. Algorithmic Data Structures (heapq & bisect)

• heapq (Priority Queue): Python heaps are min-heaps by default. Use heappush and heappop for \(O(\log N)\) operations in "Top K," Dijkstra's, or merge-K-lists problems. (Tip: Negate numbers to simulate a max-heap).python

import heapq
min_heap = []
heapq.heappush(min_heap, 5)
smallest = heapq.heappop(min_heap)


• bisect (bisect_left / bisect_right): Runs binary search on a sorted list in \(O(\log N)\) time, returning the exact insertion index. It saves you from writing binary search while loops from scratch when you just need a boundary index.python

import bisect
arr = [10, 20, 20, 30]
idx = bisect.bisect_left(arr, 20)  # Returns 1 (first occurrence)


Quick Reference Table



Function / Tool	Time Complexity	Best Interview Use Case
enumerate()	O(1) per step	Tracking indices during Two Pointers or Sliding Window
Counter()	O(N) to build	Anagrams, character frequencies, Top K elements
defaultdict()	O(1) lookup	Building graph adjacency lists or grouping anagrams
heapq	\(O(\log N)\) push/pop	Kth largest/smallest element, scheduling, shortest path
bisect_left()	\(O(\log N)\)	Finding insertion points or boundaries in sorted arrays
divmod(a, b)	O(1)	Getting (a // b, a % b) at once (great for digit/base math)


If you'd like to dive deeper into any of these, let me know:
• A specific pattern (e.g., sliding window, graphs, binary search)
• Tricky edge cases (like custom sorting or max-heaps)
I can share runnable code templates for your interview prep.

'''
