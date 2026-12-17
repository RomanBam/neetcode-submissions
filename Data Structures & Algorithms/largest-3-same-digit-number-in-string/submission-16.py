class Solution:
    def largestGoodInteger(self, num: str) -> str:
        best = ''

        for i in range(len(num) - 2):
            curr = num[i:i+4]
            if curr[0] == curr[1]:
                best = max(best,curr)
        return best