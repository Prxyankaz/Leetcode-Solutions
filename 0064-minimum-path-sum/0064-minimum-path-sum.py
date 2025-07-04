class Solution:
    def helper(self,dp,i,j,grid):
        if i<0 or j<0:
            return float('inf')
        if i==0 and j==0:
            return grid[i][j]
        if dp[i][j]!=-1:
            return dp[i][j]
        top=grid[i][j]+self.helper(dp,i-1,j,grid)
        left=grid[i][j]+self.helper(dp,i,j-1,grid)
        dp[i][j]=min(top,left)
        return dp[i][j]
    def minPathSum(self, grid: List[List[int]]) -> int:
        n=len(grid)
        m=len(grid[0])
        dp=[[-1 for i in range(len(grid[0]))]for i in range(len(grid))]
        
        return self.helper(dp,n-1,m-1,grid)