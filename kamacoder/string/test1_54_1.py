s = input()
arr = []
for i in s:
    if i.isdigit():
        arr.append("number")
    else:
        arr.append(i)
print(''.join(arr))