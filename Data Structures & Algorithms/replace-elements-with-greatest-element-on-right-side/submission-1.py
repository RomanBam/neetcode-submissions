class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for i, nums in arr:
            if nums[i] > nums[i+1]:
                nums[i] = nums[i+1]
                nums[i-1] == -1
        