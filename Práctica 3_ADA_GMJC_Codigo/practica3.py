import argparse, random, time, resource
from array import array

SIZES_Q = [1000,5000,10000,50000,100000,500000,1000000,5000000,10000000]
SIZES_M = [16,32,64,128,256,512]

def quickselect(a, k):
    if not 1 <= k <= len(a): raise ValueError('k fuera de rango')
    target = k-1
    lo, hi = 0, len(a)-1
    while lo < hi:
        pivot = a[(lo+hi)//2]
        i, j = lo, hi
        while i <= j:
            while a[i] < pivot: i += 1
            while a[j] > pivot: j -= 1
            if i <= j:
                a[i], a[j] = a[j], a[i]
                i += 1; j -= 1
        if target <= j: hi = j
        elif target >= i: lo = i
        else: return a[target]
    return a[lo]

class Matrix:
    def __init__(self, n, flat):
        self.n, self.flat = n, flat
        self.data = array('q', [0])*(n*n) if flat else [[0]*n for _ in range(n)]
    def get(self, i, j):
        return self.data[i*self.n+j] if self.flat else self.data[i][j]
    def set(self, i, j, x):
        if self.flat: self.data[i*self.n+j] = x
        else: self.data[i][j] = x

def traditional(a,b):
    n=a.n; c=Matrix(n,a.flat)
    for i in range(n):
        for j in range(n):
            s=0
            for k in range(n): s += a.get(i,k)*b.get(k,j)
            c.set(i,j,s)
    return c

def add(a,b,sign=1):
    c=Matrix(a.n,a.flat)
    for i in range(a.n):
        for j in range(a.n): c.set(i,j,a.get(i,j)+sign*b.get(i,j))
    return c

def block(a,r,c):
    h=a.n//2; b=Matrix(h,a.flat)
    for i in range(h):
        for j in range(h): b.set(i,j,a.get(r*h+i,c*h+j))
    return b

def strassen(a,b,cutoff=32):
    if a.n <= cutoff: return traditional(a,b)
    a11,a12,a21,a22=[block(a,i,j) for i,j in [(0,0),(0,1),(1,0),(1,1)]]
    b11,b12,b21,b22=[block(b,i,j) for i,j in [(0,0),(0,1),(1,0),(1,1)]]
    def mul(x,y): return strassen(x,y,cutoff)
    m1=mul(add(a11,a22),add(b11,b22))
    m2=mul(add(a21,a22),b11)
    m3=mul(a11,add(b12,b22,-1))
    m4=mul(a22,add(b21,b11,-1))
    m5=mul(add(a11,a12),b22)
    m6=mul(add(a21,a11,-1),add(b11,b12))
    m7=mul(add(a12,a22,-1),add(b21,b22))
    h=a.n//2; c=Matrix(a.n,a.flat)
    for i in range(h):
        for j in range(h):
            p,q,r,s,t,u,v=[m.get(i,j) for m in (m1,m2,m3,m4,m5,m6,m7)]
            c.set(i,j,p+s-t+v); c.set(i,j+h,r+t)
            c.set(i+h,j,q+s); c.set(i+h,j+h,p-q+r+u)
    return c

def main():
    p=argparse.ArgumentParser(); p.add_argument('problem',choices=['quick','matrix']); p.add_argument('n',type=int)
    p.add_argument('--bits',type=int,choices=[32,64],default=32); p.add_argument('--k',type=int)
    p.add_argument('--layout',choices=['2d','flat'],default='flat'); p.add_argument('--algo',choices=['traditional','strassen'],default='strassen')
    args=p.parse_args(); n=args.n; rng=random.Random(2026)
    if args.problem=='quick':
        if n not in SIZES_Q: p.error('n no permitido')
        a=array('i' if args.bits==32 else 'q',range(1,n+1)); assert a.itemsize*8==args.bits
        rng.shuffle(a); k=args.k if args.k is not None else (n+1)//2
        start=time.perf_counter(); result=quickselect(a,k); elapsed=time.perf_counter()-start
        assert result==k; print('resultado:',result)
    else:
        if n not in SIZES_M: p.error('n no permitido')
        a,b=Matrix(n,args.layout=='flat'),Matrix(n,args.layout=='flat')
        for i in range(n):
            for j in range(n): a.set(i,j,rng.randint(-9,9)); b.set(i,j,rng.randint(-9,9))
        start=time.perf_counter(); c=(strassen if args.algo=='strassen' else traditional)(a,b); elapsed=time.perf_counter()-start
        # Verificacion de tres entradas fuera del cronometro.
        for i,j in [(0,0),(n//2,n//2),(n-1,n-1)]: assert c.get(i,j)==sum(a.get(i,k)*b.get(k,j) for k in range(n))
        print('C[0,0]:',c.get(0,0))
    print(f'tiempo_s={elapsed:.9f}, pico_RSS_MiB={resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024:.3f}') # Linux
if __name__=='__main__': main()
