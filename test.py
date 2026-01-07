set1 = set(map(int, input("Enter first set: ").split()))
set2 = set(map(int, input("Enter second set: ").split()))

# اشتراک
print("Intersection:", set1 & set2)
# اجتماع
print("Union:", set1 | set2)
# تفاضل (عناصر set1 که در set2 نیستند)
print("Difference (set1 - set2):", set1 - set2)
odd_set1 = []
for i in set1:
    if i % 2 == 1 and i not in odd_set1:
        odd_set1.append(i)
print("Odd elements of set1:", odd_set1)

even_set2 = []
for j in set2:
    if j % 2 == 0 and j not in even_set2:
        even_set2.append(j)
print("Even elements of set2:", even_set2)
# ماکسیمم مجموعه اول
max_val = set1[0]
for i in set1:
    if i > max_val:
        max_val = i
print("Max of set1:", max_val)

# مینیمم مجموعه دوم
min_val = set2[0]
for j in set2:
    if j < min_val:
        min_val = j
print("Min of set2:", min_val)
# حذف اعضای فرد مجموعه اول
i = 0
while i < len(set1):
    if set1[i] % 2 == 1:
        set1.remove(set1[i])
    else:
        i += 1
print(set1)