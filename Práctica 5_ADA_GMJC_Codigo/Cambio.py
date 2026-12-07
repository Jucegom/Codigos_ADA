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
