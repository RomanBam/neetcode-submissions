class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for nums in arr:
            if nums[arr] > nums[arr+1]:
                nums[arr] = nums[arr+1]
                nums[arr-1] == -1
        