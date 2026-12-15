class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        minLength = float('inf')
        curr_sum = 0
        index = 0

        for i in range(len(nums)):
            curr_sum += nums[i]

            while curr_sum >= target:
                minLength = min(minLength, i - index + 1)
                curr_sum -= nums[index]
                index += 1

        if minLength == float('inf'):
            return 0

        return minLength