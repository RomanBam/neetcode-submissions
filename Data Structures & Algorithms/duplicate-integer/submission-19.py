class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashset = {}

        for num in nums: 
            if num not in hashset:
                hashset.append(num)
            else:
                return True
        return False