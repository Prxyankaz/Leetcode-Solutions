class Solution:
    def helper(self,i:int,j:int, m: int, n: int,dp)->int: 
        if i>m-1 or j>n-1:
            return 0
        if i==m-1 and j==n-1:
            return 1
        if dp[i][j]!=-1:
            return dp[i][j]
        l=self.helper(i+1,j,m,n,dp)
        r=self.helper(i,j+1,m,n,dp)
        dp[i][j]=l+r
        return  dp[i][j]

    def uniquePaths(self, m: int, n: int) -> int:
        dp= [[-1 for _ in range(n)] for _ in range(m)]
        
        return self.helper(0,0,m,n,dp)