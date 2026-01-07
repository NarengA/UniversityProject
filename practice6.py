a = float(input())
b = float(input())
c = float(input())

def furmula(a, b, c):
    if a == 0 and b == 0:
        return ["IMPOSSIBLE"]
    if a == 0:
        return [f"{-c/b:.3f}"]
    delta = b**2 - 4*a*c
    if delta < 0:
        return ["IMPOSSIBLE"]
    elif delta == 0:
        root = -b / (2*a)
        return [f"{root:.3f}"]
    else:
        r1 = (-b - delta**0.5) / (2*a)
        r2 = (-b + delta**0.5) / (2*a)
        roots = sorted([r1, r2])
        return [f"{roots[0]:.3f}", f"{roots[1]:.3f}"]

result = furmula(a, b, c)
for r in result:
    print(r)