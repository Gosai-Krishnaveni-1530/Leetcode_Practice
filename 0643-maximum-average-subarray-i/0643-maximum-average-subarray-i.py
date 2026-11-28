class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        curr_average = sum(nums[0:k]) / k
        max_average = curr_average
        for i in range(k, len(nums)):
            left_val = nums[i-k]
            right_val = nums[i]
            curr_average = curr_average + (right_val - left_val) / k
            if curr_average > max_average:
                max_average = curr_average
        
        return max_average

