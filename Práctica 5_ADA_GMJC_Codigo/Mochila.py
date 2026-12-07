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
