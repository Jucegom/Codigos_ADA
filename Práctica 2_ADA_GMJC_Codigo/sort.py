from array import array
from time import perf_counter
import sys
K = 10001

def bubble(a):
    for end in range(len(a), 1, -1):
        changed = False
        for j in range(1, end):
            if a[j-1] > a[j]:
                a[j-1], a[j] = a[j], a[j-1]
                changed = True
        if not changed:
            break

def merge_sort(a):
    n = len(a)
    b = array('d', [0.0]) * n
    w = 1
    while w < n:
        for l in range(0, n, 2*w):
            m, r = min(l+w,n), min(l+2*w,n)
            i, j, t = l, m, l
            while i < m and j < r:
                if a[i] <= a[j]:
                    b[t] = a[i]; i += 1
                else:
                    b[t] = a[j]; j += 1
                t += 1
            while i < m:
                b[t] = a[i]; i += 1; t += 1
            while j < r:
                b[t] = a[j]; j += 1; t += 1
        a, b = b, a
        w *= 2
    return a

class Node:
    __slots__ = ('x', 'count', 'left', 'right')
    def __init__(self, x):
        self.x, self.count = x, 1
        self.left = self.right = None

def tree_sort(a):
    root = None
    for x in a:
        if root is None:
            root = Node(x); continue
        p = root
        while True:
            if x == p.x:
                p.count += 1; break
            if x < p.x:
                if p.left is None:
                    p.left = Node(x); break
                p = p.left
            else:
                if p.right is None:
                    p.right = Node(x); break
                p = p.right
    stack, p, i = [], root, 0
    while p is not None or stack:
        while p is not None:
            stack.append(p); p = p.left
        p = stack.pop()
        for _ in range(p.count):
            a[i] = p.x; i += 1
        p = p.right

def sift(a, r, end):
    while 2*r+1 < end:
        c = 2*r+1
        if c+1 < end and a[c+1] > a[c]:
            c += 1
        if a[r] >= a[c]:
            break
        a[r], a[c] = a[c], a[r]
        r = c

def heap_sort(a):
    for i in range(len(a)//2-1, -1, -1):
        sift(a, i, len(a))
    for end in range(len(a)-1, 0, -1):
        a[0], a[end] = a[end], a[0]
        sift(a, 0, end)

def counting_sort(a):
    c = array('Q', [0]) * K
    for x in a:
        c[round(x*100)] += 1
    i = 0
    for k, count in enumerate(c):
        for _ in range(count):
            a[i] = k/100.0; i += 1

def hwm():
    with open('/proc/self/status') as f:
        for line in f:
            if line.startswith('VmHWM:'):
                return int(line.split()[1])

if __name__ == '__main__':
    method, n = sys.argv[1], int(sys.argv[2])
    a = array('d')
    with open('dataset.bin','rb') as f:
        a.fromfile(f,n)
    methods = {'Bubble':bubble,'Merge':merge_sort,'Tree':tree_sort,
               'Heap':heap_sort,'Counting':counting_sort}
    before = hwm()
    start = perf_counter()
    result = methods[method](a)
    if result is not None:
        a = result
    elapsed = perf_counter()-start
    peak = hwm()
    assert all(a[i-1] <= a[i] for i in range(1,len(a)))
    print(f'{elapsed:.9f},{before},{peak}')
