class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """

        def dfs(r,c,row,col,vis,board):

            if r < 0 or r >= row or c < 0 or c >= col:
                return

            if board[r][c] == "X":
                return
            if vis[r][c] == 1:
                return
            
            vis[r][c] = 1
            dfs(r-1,c,row,col,vis,board)
            dfs(r,c-1,row,col,vis,board)
            dfs(r+1,c,row,col,vis,board)
            dfs(r,c+1,row,col,vis,board)
            
        
        row = len(board)
        col = len(board[0])
        vis = [[0] * col for _ in range(row)]
        
        for r in range(row):
            for c in range(col):
                if r == 0 or c == 0 or r == row -1 or c == col -1:
                    if board[r][c] == "O":
                        if vis[r][c] == 0:
                            dfs(r,c, row , col ,vis,board)

        for r in range(row):
            for c in range(col):
                if board[r][c] == "O" and vis[r][c] == 0:
                    board[r][c] = "X"


