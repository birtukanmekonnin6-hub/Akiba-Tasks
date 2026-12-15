class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        result=[]
        for i in range(len(candies)):
            kid= candies[i]+ extraCandies
            inner=[]
            for j in range(len(candies)):
                if kid >= candies[j]:
                    inner.append(True)
                else:
                    inner.append(False)
            if False in inner:
                result.append(False)
            else:
                result.append(True)
        return result