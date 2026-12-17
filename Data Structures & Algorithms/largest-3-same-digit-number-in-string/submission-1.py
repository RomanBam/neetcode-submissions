class Solution:
    def largestGoodInteger(self, num: str) -> str:
        best = ''

        for i in range(len(nums)-k + 1):
            curr = nums[i:i+k]
            if curr[0] == cur[1] == cur[2]:
                best = max(best,curr)
        return best