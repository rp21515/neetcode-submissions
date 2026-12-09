class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        red_arr = []
        white_arr = []
        blue_arr = []
        for num in nums:
            if num == 0:
                red_arr.append(num)
            elif num == 1:
                white_arr.append(num)
            else:
                blue_arr.append(num)
        nums.clear()
        nums += red_arr + white_arr + blue_arr
