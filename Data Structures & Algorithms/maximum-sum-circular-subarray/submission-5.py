class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
       globMax, globMin = nums[0], nums[0]
       currMax, currMin = 0 , 0 
       total = 0
       for n in nums:
            currMax = max(currMax + n, n)
            currMin = min(currMin + n, n)
            total += n
            globMax = max(globMax + n, n)
            globMin = min(globMin + n, n)
       return max(globMax + total - globMin) if globMin > 0 else globMax