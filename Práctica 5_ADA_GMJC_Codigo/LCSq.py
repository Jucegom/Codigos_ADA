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
