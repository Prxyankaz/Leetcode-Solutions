class Solution(object):
    def numEnclaves(self, board):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        visited=[[0 for i in range(len(board[0]))] for j in range(len(board))]
        rows = len(board)
        cols = len(board[0])
          
        def dfs(i,j):
            
            if i < 0 or i >= rows or j < 0 or j >= cols or board[i][j] != 1 or visited[i][j]==1:
                return

            visited[i][j] = 1
            
            for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
                dfs(i + dx, j + dy)


         # Top and Bottom rows
        for j in range(cols):
            if board[0][j] == 1:
                dfs(0, j)
            if board[rows - 1][j] == 1:
                dfs(rows - 1, j)

        # Left and Right columns (excluding corners to avoid repeat)
        for i in range(rows):
            if board[i][0] == 1:
                dfs(i, 0)
            if board[i][cols - 1] == 1:
                dfs(i, cols - 1)
        count=0
        for i in range(rows):
            for j in range(cols):
                if board[i][j] == 1 and visited[i][j]==0:
                    count+=1
                
        return count