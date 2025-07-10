class Solution:
    def compress(self, char: List[str]) -> int:
        i,j=0,0
       
        prev=0
        while j<len(char):
            count=0
            while j<len(char) and char[i]==char[j]:
                j+=1
                count+=1
            char[prev]=char[i]
            prev+=1
            if count>1:

                for c in str(count):
                    char[prev]=c
                    prev+=1
            i=j
        return prev