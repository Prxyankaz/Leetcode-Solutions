class Solution(object):
    from collections import deque
    def findCircleNum(self, isConnected):
        """
        :type isConnected: List[List[int]]
        :rtype: int
        """

        provinces=0
        visited=[0]*len(isConnected)
        def bfs(node):
            queue=deque([node])
            while queue:
                node=queue.popleft()
                visited[node]=1
                for i in range(len(isConnected)):
                    if isConnected[node][i] == 1 and not visited[i]:
                        queue.append(i)
        for i in range(len(isConnected)):
            if not visited[i]:
                bfs(i)
                provinces+=1
        return provinces