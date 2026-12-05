class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]):
        one_counter = 0
        max_count = 0
        for num in nums:
            if num == 1:
                one_counter += 1
                max_count = max(max_count, one_counter)
            else:
                one_counter = 0

        return max_count

        