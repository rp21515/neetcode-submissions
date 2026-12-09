class Solution:
    def sortColors(self, nums: List[int]) -> None:
        lo, mid, hi = 0, 0, len(nums) - 1

        while mid <= hi:
            if nums[mid] == 0:
                nums[lo], nums[mid] = nums[mid], nums[lo]   # send 0 to the front
                lo += 1
                mid += 1
            elif nums[mid] == 1:
                mid += 1                                    # 1 is already in the middle
            else:
                nums[mid], nums[hi] = nums[hi], nums[mid]   # send 2 to the back
                hi -= 1                                     # don't move mid yet