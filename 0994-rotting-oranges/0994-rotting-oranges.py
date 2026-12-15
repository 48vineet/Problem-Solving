from copy import deepcopy
from collections import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        g_c = deepcopy(grid)
        r = len(grid)
        c = len(grid[0])
        queue = deque()
        fc = 0
        
        for row in range(r):
            for col in range(c):
                if g_c[row][col] == 1:
                    fc += 1
                elif g_c[row][col] == 2:
                    queue.append((row,col))

        minute = 0
        while len(queue) != 0 and fc > 0:
            minute += 1
            rotten = len(queue)
            for _ in range(rotten):
                i , j = queue.popleft()
                for dx , dy in [(1,0) , (-1,0) , (0,1) , (0,-1)]:
                    ni , nj = i + dx , j + dy
                    if ni < 0 or ni == r or nj < 0 or nj == c:
                        continue
                    elif g_c[ni][nj] == 0 or g_c[ni][nj] == 2:
                        continue
                    
                    fc -= 1
                    g_c[ni][nj] = 2
                    queue.append((ni , nj))
        
        if fc > 0:
            return -1
        
        return minute