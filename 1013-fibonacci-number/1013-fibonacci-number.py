class Solution:
    def helper(self,n,memo):
        if n in memo:
            return memo[n]
        if n == 0:
            return 0
        if n == 1:
            return 1
        memo[n]=self.helper(n-1,memo)+self.helper(n-2,memo)
        return memo[n]
    def fib(self, n: int) -> int:
        '''
        #Bottom-Up Approach (Tabulation)-build table first
        if n==0:
            return 0
        if n==1:
            return 1
        dp=[0]*(n+1)
        dp[0]=0
        dp[1]=1
        #build dp table

        for i in range(2,n+1):
            dp[i]=dp[i-1]+dp[i-2]
        return dp[n]
        '''
        #top Down approach-split into subproblem first
        memo={}
        return self.helper(n,memo)