from functools import lru_cache
from math import inf

# Mochila 0/1: cada objeto se utiliza como maximo una vez.
def mochila_rec(p, v, W):
    def f(i, c):
        if i == 0:
            return 0
        sin = f(i-1, c)
        if p[i-1] > c:
            return sin
        return max(sin, v[i-1] + f(i-1, c-p[i-1]))
    return f(len(p), W)


def mochila_memo(p, v, W):
    @lru_cache(None)
    def f(i, c):
        if i == 0:
            return 0
        sin = f(i-1, c)
        if p[i-1] > c:
            return sin
        return max(sin, v[i-1] + f(i-1, c-p[i-1]))
    return f(len(p), W)


def mochila_tab(p, v, W):
    d = [[0]*(W+1) for _ in range(len(p)+1)]
    for i in range(1, len(p)+1):
        for c in range(W+1):
            d[i][c] = d[i-1][c]
            if p[i-1] <= c:
                d[i][c] = max(d[i][c], v[i-1]+d[i-1][c-p[i-1]])
    return d[-1][W]


# Cambio: monedas positivas, ilimitadas; -1 si no hay solucion.
def cambio_rec(monedas, A):
    def f(a):
        if a == 0:
            return 0
        return min((1+f(a-m) for m in monedas if m <= a),
                   default=inf)
    r = f(A)
    return -1 if r == inf else r


def cambio_memo(monedas, A):
    @lru_cache(None)
    def f(a):
        if a == 0:
            return 0
        return min((1+f(a-m) for m in monedas if m <= a),
                   default=inf)
    r = f(A)
    return -1 if r == inf else r


def cambio_tab(monedas, A):
    d = [0] + [inf]*A
    for a in range(1, A+1):
        for m in monedas:
            if m <= a:
                d[a] = min(d[a], 1+d[a-m])
    return -1 if d[A] == inf else d[A]


# LCSq: longitud de la subsecuencia comun mas larga.
def lcsq_rec(x, y):
    def f(i, j):
        if i == 0 or j == 0:
            return 0
        if x[i-1] == y[j-1]:
            return 1+f(i-1, j-1)
        return max(f(i-1, j), f(i, j-1))
    return f(len(x), len(y))


def lcsq_memo(x, y):
    @lru_cache(None)
    def f(i, j):
        if i == 0 or j == 0:
            return 0
        if x[i-1] == y[j-1]:
            return 1+f(i-1, j-1)
        return max(f(i-1, j), f(i, j-1))
    return f(len(x), len(y))


def lcsq_tab(x, y):
    d = [[0]*(len(y)+1) for _ in range(len(x)+1)]
    for i in range(1, len(x)+1):
        for j in range(1, len(y)+1):
            if x[i-1] == y[j-1]:
                d[i][j] = 1+d[i-1][j-1]
            else:
                d[i][j] = max(d[i-1][j], d[i][j-1])
    return d[-1][-1]


# LCS: longitud de la subcadena comun mas larga.
def lcs_rec(x, y):
    def suf(i, j):
        if i == 0 or j == 0 or x[i-1] != y[j-1]:
            return 0
        return 1+suf(i-1, j-1)
    def f(i, j):
        if i == 0 or j == 0:
            return 0
        return max(suf(i, j), f(i-1, j), f(i, j-1))
    return f(len(x), len(y))


def lcs_memo(x, y):
    @lru_cache(None)
    def suf(i, j):
        if i == 0 or j == 0 or x[i-1] != y[j-1]:
            return 0
        return 1+suf(i-1, j-1)
    @lru_cache(None)
    def f(i, j):
        if i == 0 or j == 0:
            return 0
        return max(suf(i, j), f(i-1, j), f(i, j-1))
    return f(len(x), len(y))


def lcs_tab(x, y):
    d = [[0]*(len(y)+1) for _ in range(len(x)+1)]
    mejor = 0
    for i in range(1, len(x)+1):
        for j in range(1, len(y)+1):
            if x[i-1] == y[j-1]:
                d[i][j] = 1+d[i-1][j-1]
                mejor = max(mejor, d[i][j])
    return mejor


ALGORITMOS = {
    'Mochila': (mochila_rec, mochila_memo, mochila_tab),
    'Cambio': (cambio_rec, cambio_memo, cambio_tab),
    'LCSq': (lcsq_rec, lcsq_memo, lcsq_tab),
    'LCS': (lcs_rec, lcs_memo, lcs_tab),
}
