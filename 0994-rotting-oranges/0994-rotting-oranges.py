from copy import deepcopy
from collections import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        gridCopy = deepcopy(grid)
        row = len(grid)
        col = len(grid[0])
        queue = deque()
        freshCount = 0

        for r in range(row):
            for c in range(col):
                if gridCopy[r][c] == 1:
                    freshCount +=1
                elif gridCopy[r][c] == 2:
                    queue.append((r,c))
        
        minutes = 0

        while len(queue) != 0 and freshCount > 0:
            minutes += 1
            rotten = len(queue)

            for _ in range(rotten):
                i , j = queue.popleft()
                for dx , dy in [(1,0),(-1,0),(0,1),(0,-1)]:
                    new_i , new_j = dx + i , dy + j
                    if new_i < 0 or new_i >= row or new_j < 0 or new_j >= col:
                        continue
                    
                    if gridCopy[new_i][new_j] == 1:
                        freshCount -= 1
                        gridCopy[new_i][new_j] = 2
                        queue.append((new_i ,new_j))
        
        if freshCount > 0:
            return -1
        
        return minutes


                        
            


