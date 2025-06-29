class Solution:
    def longestPalindrome(self, s: str) -> int:
        mpp={}
        for i in s:
            if i in mpp:
                mpp[i]+=1
            else:
                mpp[i]=1
        count=0
        flag=False
        for y in mpp.values():
            if y%2==0:
                count+=y
            else:
                
                count+=y-1
                flag=True
        if flag==True:
            count+=1
        return count
