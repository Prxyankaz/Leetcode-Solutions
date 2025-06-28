class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool: 
        from collections import Counter
        #RETURN FALSE IF THERE IS NOT ENOUGH NUMBER OF CHAR OF ANY LETTERS
        board_count = Counter(char for row in board for char in row)
        word_count = Counter(word)

        for c in word_count:
            if word_count[c] > board_count.get(c, 0):
                return False


        visited=[[0 for j in range(len(board[0]))]for i in range(len(board))] 
        directions=[(-1,0),(1,0),(0,1),(0,-1)]
        def dfs(i,j,index):
            visited[i][j]=1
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