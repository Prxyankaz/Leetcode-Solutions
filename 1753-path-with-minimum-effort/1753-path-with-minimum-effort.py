class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        n=len(heights)
        m=len(heights[0])
        dist=[[float('inf') for _ in range(len(heights[0]))] for i in range(len(heights))]
        
        import heapq
        #diff,row,col
        pq=[(0,0,0)]
        dr=[-1,0,1,0]
        dc=[0,1,0,-1]
        while pq:
            diff,row,col=heapq.heappop(pq)
            if row==n-1 and col==m-1:
                return diff
            for i in range(4):
                newr=row+dr[i]
                newc=col+dc[i]
                if 0<=newr<n and 0<=newc<m :
                    newEffort=max(abs(heights[row][col]-heights[newr][newc]),diff)
                    if newEffort<dist[newr][newc]:
                        dist[newr][newc]=newEffort
                        heapq.heappush(pq,( dist[newr][newc],newr,newc))


