class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        g=""
        
        for i in range(len(str1),0,-1):
            if len(str1)%i==0 and len(str2)%i==0:
                l=len(str1)//i
                j=len(str2)//i
                if str1[:i]==str2[:i] and str1[:i]* l==str1 and str2[:i]*j==str2:
                    g=str1[:i]
                    break
        return g
        


