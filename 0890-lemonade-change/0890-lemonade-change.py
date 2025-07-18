class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        mpp={5:0,10:0,20:0}
        for i in bills:
            if i==5:
                mpp[i]+=1
                
            if i==10:
                if mpp[5]>=1:
                    mpp[5]-=1
                    mpp[i]+=1
                    
                else:
                    return False
            if i==20:
                if (mpp[5]>=1 and mpp[10]>=1):
                    mpp[5]-=1
                    mpp[10]-=1
                    mpp[i]+=1
                elif mpp[5]>=3:
                    mpp[5]-=3
                else:
                    return False
        return True


