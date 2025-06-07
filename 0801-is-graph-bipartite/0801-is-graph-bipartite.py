class Solution(object):
    def isBipartite(self, graph):
        """
        :type graph: List[List[int]]
        :rtype: bool
        """

        from collections import deque
        colourArray = [-1] * len(graph)

        def bfs(i,c):
            q=deque([(i,c)])
            while q:
                node,colour=q.popleft()
                colourArray[node]=colour
                for j in range(len(graph[node])):
                    if colourArray[graph[node][j]]==-1:
                        q.append((graph[node][j],1-colour))
                    elif colourArray[graph[node][j]]==colour:
                        return False
            return True
        

        
        for i in range(len(graph)):
            
            if colourArray[i] == -1:
                if bfs(i, 0)==False:
                    return False
        return True
