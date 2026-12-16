class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:
        hashset = set()

        for num in nums:
            if num not in hashset:
                hashset.add(num)
            else:
                return False
        return len(set(nums)) == n and max(nums) - min(nums) == n - 1