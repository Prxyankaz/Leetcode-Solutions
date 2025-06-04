class Solution(object):
    def solve(self, board):
        """
        :type board: List[List[str]]
        :rtype: None Do not return anything, modify board in-place instead.
        """
        #start dfs from all boundary o's and mark them as visited in visited array
        #convert the unmarked o's to x

        visited=[[0 for i in range(len(board[0]))] for j in range(len(board))]
        
        def dfs(i,j):
            
            if i < 0 or i >= rows or j < 0 or j >= cols or board[i][j] != "O" or visited[i][j]:
                return

            visited[i][j] = 1
            
            for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
                dfs(i + dx, j + dy)


        rows = len(board)
        cols = len(board[0])

        # Top and Bottom rows
        for j in range(cols):
            if board[0][j] == 'O':
                dfs(0, j)
            if board[rows - 1][j] == 'O':
                dfs(rows - 1, j)

        # Left and Right columns (excluding corners to avoid repeat)
        for i in range(rows):
            if board[i][0] == 'O':
                dfs(i, 0)
            if board[i][cols - 1] == 'O':
                dfs(i, cols - 1)
        
        for i in range(rows):
            for j in range(cols):
                if board[i][j] == 'O' and visited[i][j]==0:
                    board[i][j] = 'X'
                
