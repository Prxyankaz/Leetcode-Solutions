class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool: 
        visited=[[0 for j in range(len(board[0]))]for i in range(len(board))] 
        
        def dfs(i,j,index):
            if board[i][j] != word[index]:
                return False
            visited[i][j]=1
            directions=[(-1,0),(1,0),(0,1),(0,-1)]
            if index==len(word)-1:
                return True
            for x,y in directions:
                di=i+x
                dj=j+y
                if 0<=di<len(board) and 0<=dj<len(board[0]) and visited[di][dj]!=1 and index<len(word)-1:
                    if board[di][dj]==word[index+1]:
                        if dfs(di, dj, index + 1):
                            return True
            visited[i][j] = 0  # Backtrack
            return False
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j]==word[0]:
                    if dfs(i,j,0):
                        return True
        return False