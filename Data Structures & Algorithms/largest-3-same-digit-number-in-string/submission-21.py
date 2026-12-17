class Solution:
    def largestGoodInteger(self, num: str) -> str:
        best = ''

        for i in range(len(num) - 3):
            curr = num[i:i+2]
            if curr[0] == curr[1] == curr[2]:
                best = max(best,curr)
        return best