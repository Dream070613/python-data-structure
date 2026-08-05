class Solution:
    def generateMatrix(self, n: int) -> List[List[int]]:
        matrix = [[0]*n for _ in range(n)]
        startx = 0
        starty = 0
        loop = n//2
        mid = n//2
        count = 1
        for i in range(1,loop+1):
            for j in range(starty,n-i):
                matrix[startx][j] = count
                count += 1
            for j in range(startx,n-i):
                matrix[j][n-i] = count
                count += 1
            for j in range(n-i,starty,-1):
                matrix[n-i][j] = count
                count += 1
            for j in range(n-i,startx,-1):
                matrix[j][starty] = count
                count += 1
            startx += 1
            starty += 1
        if n%2!=0:
            matrix[mid][mid] = count
        return matrix