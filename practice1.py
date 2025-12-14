reshte = input()
word = input()
new_reshte = ''
for i in reshte:
    if i not in word:
        new_reshte += i
    elif i in word:
        new_reshte += '*'
print(new_reshte)