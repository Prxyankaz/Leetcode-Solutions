class Solution(object):
    def findCenter(self, edge):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        p,q=edge[0]
        for i in range(1,len(edge)):
            if edge[i][1]==p :
                return p
            if edge[i][0]==p :
                return p
            if edge[i][1]==q  :
                return q
            if edge[i][0]==q:
                return q