class Solution:
    def largestGoodInteger(self, num: str) -> str:
        best = ''

        for i in range(len(num) - 2):
            curr = num[i:i+1]
            if curr[i] == curr[i+1] == curr[i+2]:
                best = max(best,curr)
        return best