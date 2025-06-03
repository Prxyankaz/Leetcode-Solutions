class Solution(object):
    def updateMatrix(self, mat):
        """
        :type mat: List[List[int]]
        :rtype: List[List[int]]
        """
        visited = [[0 for _ in range(len(mat[0]))] for _ in range(len(mat))]
        q=deque()
        for row in range(len(mat)):
            for col in range(len(mat[0])):
                if mat[row][col]==0:
                    q.append((row,col,0))
                    visited[row][col]=1
      
       
        result = [[0 for _ in range(len(mat[0]))] for _ in range(len(mat))]
        directions=[(1,0),(-1,0),(0,1),(0,-1)]
        while q:
            
            r,c,d=q.popleft()
           
            result[r][c]=d
            for dx,dy in directions:
                nr=r+dx
                nc=c+dy

                if 0<=nr<len(mat) and 0<=nc<len(mat[0]) and not visited[nr][nc] and mat[nr][nc]==1:
                    nd=d+1
                    q.append((nr,nc,nd))
                    visited[nr][nc]=1

        print(visited)
        return result