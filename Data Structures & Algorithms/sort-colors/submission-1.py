class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        counts = [0, 0, 0]
        for num in nums:
            counts[num] += 1             # pass 1: count each colour

        i = 0
        for colour in range(3):          # pass 2: overwrite nums
            for _ in range(counts[colour]):
                nums[i] = colour
                i += 1
