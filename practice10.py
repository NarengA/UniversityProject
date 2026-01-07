f = open("output.txt","r")
l = f.read()
l = list(map(int,l.split()))
for j in range(len(l)-1):
    for i in range(len(l)-j-1):
        if l[i] > l[i+1]:
            temp = l[i]
            l[i] = l[i+1]
            l[i+1] = temp
print(l)
f.close()