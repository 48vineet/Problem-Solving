from collections import deque
class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        r , c = len(mat) , len(mat[0])
        queue = deque()
        res = [[-1] * c for _ in range(r)]

        for i in range(r):
            for j in range(c):
                if mat[i][j] == 0:
                    res[i][j] = 0
                    queue.append((i,j))
        
        while queue:
            i , j = queue.popleft()
            for dx , dy in [(0,1), (0,-1), (1,0) , (-1,0)]:
                x = i + dx
                y = j + dy

                if x < 0 or x >= r or y < 0 or y >= c:
                    continue

                if res[x][y] == -1:
                    res[x][y] = res[i][j] + 1
                    queue.append((x,y))
        
        return res