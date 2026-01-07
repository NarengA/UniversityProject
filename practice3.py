ls = list(map(int,input().split()))
ls1 = ls.copy()
ls2 = ls.copy()
for i in ls:
    ls.remove(i)
    if i in ls:
        for i in ls1:
            ls1.remove(i)
print(ls1)
if ls1 == ls2:
    print("yes")
else:
    print("no")