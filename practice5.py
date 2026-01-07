def fact(n):
    if n <= 1:
        return 1
    return n * fact(n - 1)

def comb(n, m):
    if m > n or m < 0:
        return 0
    return fact(n) // (fact(m) * fact(n - m))

def calc(n):
    s = 0
    for i in range(1, n + 1):
        prod = 1
        for j in range(1, i + 1):
            prod *= comb(i, j)
        s += prod
    return s

n = int(input())
print(calc(n))
