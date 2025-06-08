class Solution(object):
    def findOrder(self, numCourses, prerequisites):
        """
        :type numCourses: int
        :type prerequisites: List[List[int]]
        :rtype: List[int]
        """
        adjlist = [[] for _ in range(numCourses)]
        for dest, src in prerequisites:
            adjlist[src].append(dest)
        print(adjlist)


        def dfs(i,visited,dfsVisit,result):
            visited[i]=1
            dfsVisit[i]=1
            
            for j in adjlist[i]:
                if visited[j]!=1:
                    
                    if dfs(j,visited,dfsVisit,result):
                        return True

                elif dfsVisit[j]==1:
                    return True
            dfsVisit[i]=0
            result.append(i)
            return False

                        

        result=[]
        visited=[0]*numCourses
        dfsVisit=[0]*numCourses
        for i in range(numCourses):
            if visited[i]!=1:
                if dfs(i,visited,dfsVisit,result):
                    return []
        return result[::-1]