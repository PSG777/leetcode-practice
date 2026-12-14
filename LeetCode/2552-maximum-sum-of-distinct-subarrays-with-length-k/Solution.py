class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        freq = {}
        runSum = 0
        maxSum = 0

        for i in range(len(nums)):
            freq[nums[i]] = freq.get(nums[i], 0) + 1
            runSum += nums[i]

            if i >= k:
                freq[nums[i-k]] -= 1
                runSum -= nums[i-k]

                if freq[nums[i-k]] == 0:
                    del freq[nums[i-k]]

            if i >= k - 1 and len(freq) == k:
                maxSum = max(maxSum, runSum)

        return maxSum