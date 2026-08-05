# 前缀和
def main():
    import sys
    dates = sys.stdin.read().split()
    index = 0
    n = int(dates[index])
    index += 1
    m = int(dates[index])
    index += 1
    sum = 0
    res = []
    for i in range(n):
        vec = []
        for j in range(m):
            num = int(dates[index])
            index += 1
            vec.append(num)
            sum += num
        res.append(vec)
    x = [0]*n
    for i in range(n):
        for j in range(m):
            x[i] += res[i][j]
    y = [0]*m
    for i in range(m):
        for j in range(n):
            y[i] += res[j][i]
    result = float('inf')
    cutx = 0
    for i in range(n):
        cutx += x[i]
        result = min(result,abs(sum-cutx-cutx))
    cuty = 0
    for i in range(m):
        cuty += y[i]
        result = min(result,abs(sum-cuty-cuty))
    print(result)
if __name__ == '__main__':
    main()