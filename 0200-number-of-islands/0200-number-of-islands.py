class Solution(object):
    def numIslands(self, grid):
        """
        :type grid: List[List[str]]
        :rtype: int
        """
        visited=[[0 for _ in range(len(grid[0]))]for _ in range(len(grid))]
        print(visited)
        def dfs(i,j):
            if i<0 or i>=len(grid) or j<0 or j>=len(grid[0]) or grid[i][j]!="1" or visited[i][j]==1:
                return 
            visited[i][j]=1
            for dx,dy in [(-1,0),(1,0),(0,1),(0,-1)]:
                dfs(dx+i,dy+j)



        count=0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]=="1" and visited[i][j]==0:
                    count+=1
                    dfs(i,j)
        return count