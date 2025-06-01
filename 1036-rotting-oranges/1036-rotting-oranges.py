class Solution(object):
    def orangesRotting(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        q=deque()
        fresh=0
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j]==2:
                    q.append((i,j,0))
                elif grid[i][j] == 1:
                    fresh += 1
     
        time=0
        directions = [(-1,0), (1,0), (0,-1), (0,1)] 
        while q:

            i,j,t=q.popleft()
            time=max(time,t)
            for dx,dy in directions:
                ni,nj = i+dx,j+dy
                if 0 <= ni < len(grid) and 0 <= nj < len(grid[0]) and grid[ni][nj] == 1:
                    grid[ni][nj] = 2
                    fresh-=1
                    q.append((ni, nj, t + 1))
        return time if fresh == 0 else -1