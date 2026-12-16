from copy import deepcopy
class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        
        def dfs(i , j , vis , row , col , initial_color, new_color):

            if i < 0 or i >= row or j < 0 or j >= col:
                return

            if vis[i][j] != initial_color:
                return

            if vis[i][j] == new_color:
                return

            vis[i][j] = new_color

            dfs(i+1 ,j , vis , row , col , initial_color, new_color)
            dfs(i, j+1 , vis , row , col , initial_color, new_color)
            dfs(i-1 ,j , vis , row , col , initial_color, new_color)
            dfs(i,j-1 , vis , row , col , initial_color, new_color)
            
        
        
        vis = deepcopy(image)
        row = len(image)
        col = len(image[0])

        initial_color = vis[sr][sc]


        if vis[sr][sc] == color:
            return image

        dfs(sr , sc , vis , row , col , initial_color , color)
        return vis



