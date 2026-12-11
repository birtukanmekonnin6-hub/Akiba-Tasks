class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        result=[]
        if len(word2)==len(word1):
            for i in range(len(word1)):
                result.append(word1[i])
                result.append(word2[i])
        elif len(word1) <  len(word2):
            for i in range(len(word2)):
                if i <len(word1):
                    result.append(word1[i])
                    result.append(word2[i])
                else:
                    result.append(word2[i])
        elif len(word1) >len(word2):
            for i in range(len(word1)):
                if i <len(word2):
                    result.append(word1[i])
                    result.append(word2[i])
                else:
                    result.append(word1[i])
        result1="".join(result)
        return result1
        
        
