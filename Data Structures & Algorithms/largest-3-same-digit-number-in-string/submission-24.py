class Solution:
    def largestGoodInteger(self, num: str) -> str:
        best = []
        k = 3

        for i in range(len(num) - k + 1):
            curr = num[i:i+k]
            if curr[0] == curr[1] == curr[2]:
                best = max(best,curr)
        return best