dic = input()
dic = eval(dic)
def Nomreh(dic):
    mean = []
    for i in dic:
        s = 0
        for j in dic[i]:
            s += j
        avg = s / len(dic[i])
        mean.append(avg)
    return mean
a = Nomreh(dic)
print(a)