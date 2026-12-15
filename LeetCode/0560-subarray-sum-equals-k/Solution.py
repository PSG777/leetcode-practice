class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        curr_sum = 0
        count = 0
        freq = {0: 1}

        for num in nums:
            curr_sum += num

            if curr_sum - k in freq:
                count += freq[curr_sum - k]

            freq[curr_sum] = freq.get(curr_sum, 0) + 1

        return count
        


        