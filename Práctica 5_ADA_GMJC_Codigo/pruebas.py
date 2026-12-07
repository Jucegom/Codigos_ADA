from algoritmos import ALGORITMOS
from itertools import combinations
from collections import deque
from time import perf_counter_ns
from statistics import median
import csv, platform, random, gc

CASOS = {
 'Mochila': [
  ('M1', ([10,20,30],[60,100,120],50), 220),
  ('M2', ([2,3,4],[4,5,7],5), 9),
  ('M3', ([5,6],[8,9],4), 0),
  ('M4', ([],[],10), 0),
  ('M5', ([2,2,3],[4,4,6],4), 8)],
 'Cambio': [
  ('C1', ([1,3,4],6), 2),
  ('C2', ([1,5,10,25],30), 2),
  ('C3', ([4,6],7), -1),
  ('C4', ([2,5],0), 0),
  ('C5', ([2,3],7), 3)],
 'LCSq': [
  ('Q1', ('ABCBDAB','BDCABA'), 4),
  ('Q2', ('ABCD','ACBD'), 3),
  ('Q3', ('ABC','XYZ'), 0),
  ('Q4', ('','ABC'), 0),
  ('Q5', ('AAAA','AA'), 2)],
 'LCS': [
  ('S1', ('ABABC','BABCA'), 4),
  ('S2', ('ABCD','ACBD'), 1),
  ('S3', ('ABC','XYZ'), 0),
  ('S4', ('','ABC'), 0),
  ('S5', ('AAAA','AA'), 2)]}

# Oraculos independientes para entradas pequenas.
def oracle_mochila(p, v, W):
    return max(sum(v[i] for i in s)
               for k in range(len(p)+1)
               for s in combinations(range(len(p)), k)
               if sum(p[i] for i in s) <= W)


def oracle_cambio(m, A):
    q = deque([(0,0)])
    visto = {0}
    while q:
        a, k = q.popleft()
        if a == A:
            return k
        for c in m:
            b = a+c
            if b <= A and b not in visto:
                q.append((b,k+1))
                visto.add(b)
    return -1


def oracle_lcsq(x, y):
    for k in range(len(x), -1, -1):
        for s in combinations(x, k):
            it = iter(y)
            if all(c in it for c in s):
                return k
    return 0


def oracle_lcs(x, y):
    return max((j-i for i in range(len(x)+1)
                for j in range(i,len(x)+1) if x[i:j] in y),
               default=0)

ORACULOS = dict(zip(ALGORITMOS, (oracle_mochila, oracle_cambio,
                                 oracle_lcsq, oracle_lcs)))


def validar():
    filas = []
    for nombre, casos in CASOS.items():
        for ident, args, esperado in casos:
            r = [f(*args) for f in ALGORITMOS[nombre]]
            assert ORACULOS[nombre](*args) == esperado
            assert r == [esperado]*3, (ident,r)
            filas.append([nombre,ident,repr(args),esperado,*r])
    with open('validacion.csv','w',newline='') as f:
        w = csv.writer(f); w.writerow(['problema','caso','entrada',
             'esperado','rec','memo','tab']); w.writerows(filas)
    rng = random.Random(2026)
    for _ in range(100):
        n = rng.randrange(0,8)
        p = [rng.randint(1,8) for _ in range(n)]
        v = [rng.randint(0,20) for _ in range(n)]
        x = ''.join(rng.choices('ABC',k=rng.randrange(8)))
        y = ''.join(rng.choices('ABC',k=rng.randrange(8)))
        datos = {'Mochila':(p,v,rng.randrange(16)),
                 'Cambio':(rng.sample(range(1,7),3),rng.randrange(13)),
                 'LCSq':(x,y),'LCS':(x,y)}
        for nombre,args in datos.items():
            opt = ORACULOS[nombre](*args)
            assert all(f(*args)==opt for f in ALGORITMOS[nombre])
    print('20 casos fijos y 400 aleatorios: aprobados')


def medir(f,args,reps=5):
    f(*args)  # calentamiento sin reutilizar la cache
    tiempos = []
    for _ in range(reps):
        gc.collect()
        t = perf_counter_ns()
        r = f(*args)
        tiempos.append((perf_counter_ns()-t)/1e6)
    return r, median(tiempos)


def benchmark():
    filas = []
    for nombre, fs in ALGORITMOS.items():
        tamanos = {'Mochila':[8,12,16,20], 'Cambio':[8,12,16,20],
                   'LCSq':[4,6,8,10], 'LCS':[4,6,8,10]}[nombre]
        for n in tamanos:
            if nombre == 'Mochila':
                args = ([1+(i%5) for i in range(n)],
                        [1+(7*i%23) for i in range(n)], 2*n)
            elif nombre == 'Cambio':
                args = ([1,3,4],n)
            else:
                args = ('A'*n,'B'*n)
            rs = [medir(f,args) for f in fs]
            assert len({r for r,t in rs}) == 1
            filas.append([nombre,n,rs[0][0],*[t for r,t in rs]])
            print(filas[-1], flush=True)
    with open('tiempos.csv','w',newline='') as f:
        w = csv.writer(f); w.writerow(['problema','n','optimo',
             'rec_ms','memo_ms','tab_ms']); w.writerows(filas)
    print(platform.python_version(), platform.platform())

if __name__ == '__main__':
    validar()
    benchmark()
