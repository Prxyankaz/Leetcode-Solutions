class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        '''
        res=""
        k=strs[0]
        for i in range(len(k)):
            for j in range(1,len(strs)):
                if i >= len(strs[j]) or k[i]!=strs[j][i]:
                    return res
            res+=k[i]
        return res
       
        '''        
        minn=strs[0]
        res=""
        for i in range(len(strs)):
            if len(strs[i])<len(minn):
                minn=strs[i]


        for i in range(len(minn)):
            for s in strs:
                if s[i]!=minn[i]:
                    return res
                
            
            res+=minn[i]
        return res
        