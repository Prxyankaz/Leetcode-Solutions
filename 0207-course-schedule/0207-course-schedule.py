class Solution(object):
    def canFinish(self, numCourses, prerequisites):
        """
        :type numCourses: int
        :type prerequisites: List[List[int]]
        :rtype: bool
        """
        #create adjlist
        
        adjlist = [[] for _ in range(numCourses)]
        for dest, src in prerequisites:
            adjlist[src].append(dest)
        print(adjlist)


        def dfs(i,visited,dfsVisit):
            visited[i]=1
            dfsVisit[i]=1
           
            for j in adjlist[i]:
                if visited[j]!=1:
                    
                    if dfs(j,visited,dfsVisit):
                        return True

                elif dfsVisit[j]==1:
                    return True
            dfsVisit[i]=0
            return False

                        


        visited=[0]*numCourses
        dfsVisit=[0]*numCourses
        for i in range(numCourses):
            if visited[i]!=1:
                if dfs(i,visited,dfsVisit):
                    return False
        return True