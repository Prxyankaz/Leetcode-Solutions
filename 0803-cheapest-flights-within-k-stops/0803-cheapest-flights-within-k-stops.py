class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        #create adjList
        adjList=[[] for _ in range(n)]
        for u,v,w in flights:
            adjList[u].append((v,w))
        print(adjList)
        import heapq
        dist=[float('inf')]*n
        dist[src]=0
        q=[(0,src,0)]
        while q:
            stops,node,d=heapq.heappop(q)
           
            if stops>k:
                continue
            for neighbor,w in adjList[node]:
              
                if stops<=k:
                    if w + d < dist[neighbor]:
                        dist[neighbor]=w+d
                        heapq.heappush(q,(stops+1,neighbor,w+d))
        if dist[dst]==float('inf'):
            return -1
        return dist[dst]
            
