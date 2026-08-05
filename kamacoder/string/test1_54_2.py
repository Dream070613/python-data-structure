s = input()
l = len(s)
count = 0
for i in s:
    if i.isdigit():
        count += 1
new_l = l + count*5
arr = [''] * new_l
new_index = new_l - 1
old_index = l - 1
while old_index >= 0:
    if s[old_index].isdigit():
        arr[new_index-5:new_index+1] = 'number'
        new_index -= 6
    else:
        arr[new_index] = s[old_index]
        new_index -= 1
    old_index -= 1
print(''.join(arr))