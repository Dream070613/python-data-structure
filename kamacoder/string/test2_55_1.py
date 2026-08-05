k = int(input())
s = input()
l = len(s)
left = ''
right = ''
count = 0
for i in s:
    count += 1
    if count > l-k:
        left += i
    else:
        right += i
new = left + right
print(new)