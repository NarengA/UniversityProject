dic = input()
dic = eval(dic)
values = list(dic.values())
min = values[0]
max = values[0]
for name in dic:
    if dic[name] < min:
        min = dic[name]
    if dic[name] > max:
        max = dic[name]
bist = []
for name in dic:
    if dic[name] == min:
        print(name,min)
    elif dic[name] == max:
        print(name,max)
    elif dic[name] == 20:
        bist.append(name)
print(bist)
if "Sara" in dic:
    print("YES")
else:
    print("NO")
dic["Maryam"] = 34
print(dic)
