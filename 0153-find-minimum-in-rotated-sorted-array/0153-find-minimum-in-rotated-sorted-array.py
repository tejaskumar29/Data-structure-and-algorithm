class Solution:
    def findMin(self, nums: list[int]) -> int:
        left, right = 0, len(nums) - 1

        while left < right:              # stop when one element remains
            mid = (left + right) // 2

            if nums[mid] > nums[right]:  # min is strictly right of mid
                left = mid + 1
            else:                        # min is at mid or left of it
                right = mid

        return nums[left]