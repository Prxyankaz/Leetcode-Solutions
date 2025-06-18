class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        visited=[-1]*len(graph)
        def dfs(i,colour):
            visited[i]=colour
            for j in graph[i]:
                if visited[j]==-1:
                    if not dfs(j,1-colour):
                        return False
                else:
                    if colour==visited[j]:
                        return False
            return True
        for i in range(len(graph)):
            if visited[i]==-1:
                if not dfs(i,0):
                    print(visited)
                    return False
        return True
