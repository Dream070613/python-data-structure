# 前缀和
import sys
def main():
    date = sys.stdin.read().split()
    index = 0
    n = int(date[index])
    index += 1
    nums=[]
    for i in range(n):
        nums.append(int(date[i+1]))
    index += n
    sum = 0
    res=[0]*n
    for i in range(n):
        sum += nums[i]
        res[i] = sum
    while index < len(date):
        a = int(date[index])
        b = int(date[index+1])
        index += 2
        if a == 0:
            result = res[b]
        else:
            result = res[b] - res[a-1]
        print(result)
if __name__ == '__main__':
    main()