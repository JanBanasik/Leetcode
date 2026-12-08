from math import floor
class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        s = sum(nums)
        min_val = 10**5
        min_index = 0
        left_val = 0
        for i in range(len(nums) - 1):
            left_val += nums[i]
            right_val = s - left_val
            left_avg = floor(left_val / (i + 1))
            right_avg = floor(right_val / (len(nums) - i - 1) )
            diff_of_avg = abs(left_avg - right_avg)
            if diff_of_avg < min_val:
                min_val = int(diff_of_avg)
                min_index = int(i)
        if floor(s/len(nums)) < min_val:
            min_index = len(nums) - 1
        return min_index
