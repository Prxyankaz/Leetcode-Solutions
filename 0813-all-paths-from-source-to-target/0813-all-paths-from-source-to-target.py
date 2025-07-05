class Solution:
    
    def allPathsSourceTarget(self, graph: List[List[int]]) -> List[List[int]]:
        res=[]
        l=len(graph)-1
        def dfs(i,cur):
            if i==l:
                res.append(list(cur))
                return 
            for j in graph[i]:
                cur.append(j)
                dfs(j,cur)
                cur.pop()        
        dfs(0,[0])
        return res