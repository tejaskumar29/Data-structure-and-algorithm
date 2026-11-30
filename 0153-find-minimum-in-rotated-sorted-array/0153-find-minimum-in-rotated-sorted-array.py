class Solution:
    def findMin(self, nums: list[int]) -> int:
        return nums[bisect_left(nums, True, key=lambda n: n <= nums[-1])]