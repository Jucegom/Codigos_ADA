from array import array
from statistics import median
from time import perf_counter_ns
import csv
import sys

TAMANOS = (1000, 10000, 100000, 1000000, 10000000)
M = 1024

def secuencial(a, x):
    for v in a:
        if v == x:
            return True
    return False

def binaria(a, x):
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        p = lo + (hi - lo) // 2
        if a[p] == x:
            return True
        if a[p] < x:
            lo = p + 1
        else:
            hi = p - 1
    return False

def interpolacion(a, x):
    lo, hi = 0, len(a) - 1
    while lo <= hi and a[lo] <= x <= a[hi]:
        if a[lo] == a[hi]:
            return a[lo] == x
        p = lo + (hi-lo)*(x-a[lo]) // (a[hi]-a[lo])
        if a[p] == x:
            return True
        if a[p] < x:
            lo = p + 1
        else:
            hi = p - 1
    return False

class TablaHash:
    def __init__(self):
        self.buckets = [[] for _ in range(M)]
    def insertar(self, x):
        self.buckets[x % M].append(x)
    def buscar(self, x):
        for v in self.buckets[x % M]:
            if v == x:
                return True
        return False

def construir(a):
    h = TablaHash()
    for x in a:
        h.insertar(x)
    return h

def medir(f, esperado, rep, lote=1):
    muestras = []
    for _ in range(rep):
        t = perf_counter_ns()
        for _ in range(lote):
            r = f()
        dt = perf_counter_ns() - t
        assert r == esperado
        muestras.append(dt / lote / 1000)
    return median(muestras)

def main():
    assert secuencial([1, 2], 2) and not secuencial([], 2)
    assert binaria([1, 2], 2) and not binaria([], 2)
    assert interpolacion([7, 7], 7) and not interpolacion([], 7)
    assert construir([1, 2]).buscar(2)
    with open('python.csv', 'w', newline='') as out:
        w = csv.writer(out)
        w.writerow(['n','seq_us','bin_us','interp_us','hash_us','sort_bin_us','sort_interp_us','build_us'])
        for n in TAMANOS:
            raw = array('q')
            with open(f'datos/{n}.bin','rb') as f:
                raw.fromfile(f,n)
            if sys.byteorder != 'little': raw.byteswap()
            a = raw.tolist(); del raw
            seq = medir(lambda: secuencial(a,-1),False,3)
            b = a.copy()
            t = perf_counter_ns(); b.sort(); sort = (perf_counter_ns()-t)/1000
            binary = medir(lambda: binaria(b,10**9),False,3,1000)
            del b
            b = a.copy(); b[-2:] = [10**9,10**17]
            t = perf_counter_ns(); b.sort(); sort_i = (perf_counter_ns()-t)/1000
            inter = medir(lambda: interpolacion(b,10**9),True,3)
            del b
            c = [x*M for x in a]; del a
            t = perf_counter_ns(); h = construir(c); build = (perf_counter_ns()-t)/1000
            del c
            hashed = medir(lambda: h.buscar(-M),False,3)
            del h
            row = [n,seq,binary,inter,hashed,sort,sort_i,build]
            w.writerow(row); out.flush(); print(row,flush=True)
if __name__ == '__main__': main()
