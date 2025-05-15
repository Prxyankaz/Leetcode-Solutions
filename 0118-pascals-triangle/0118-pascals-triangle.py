class Solution(object):
    def generate(self, numRows):
        """
        :type numRows: int
        :rtype: List[List[int]]
        """
        res=[]
        k=-1
        for i in range(numRows):
            if i==0:
                res.append([1])
                k+=1
            elif i==1:
                res.append([1,1])
                k+=1
            else:
                m=[]
                m.append(1)
                for i in range(len(res[k])-1):
                    m.append(res[k][i]+res[k][i+1])
                m.append(1)
                res.append(m)
                k+=1


        return res