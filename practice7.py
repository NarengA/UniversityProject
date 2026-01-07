n = int(input())
def max(n):
    l = list(map(int,input().split()))
    if len(l)==n:
        max = l[0]
        for i in l:
            if max < i:
                max = i
        return max
a = max(n)
print(a)