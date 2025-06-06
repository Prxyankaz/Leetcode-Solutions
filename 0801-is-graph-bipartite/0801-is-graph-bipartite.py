class Solution(object):
    def isBipartite(self, graph):
        """
        :type graph: List[List[int]]
        :rtype: bool
        """
        colourArray = [-1] * len(graph)

        def dfs(i, c):
         
            colourArray[i] = c
            for j in graph[i]:
                if colourArray[j]==-1:
                    if dfs(j, 1 - c)==False:
                        return False
                elif colourArray[j]==c:
                    return False
            return True

        for i in range(len(graph)):
            if colourArray[i] == -1:
                if dfs(i, 0)==False:
                    return False
        return True
