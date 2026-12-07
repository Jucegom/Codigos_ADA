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
