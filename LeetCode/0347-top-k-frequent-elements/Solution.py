class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        freq = {}
        bucket = [[] for _ in range(n + 1)]

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        for key, value in freq.items():
            bucket[value].append(key)

        res = []

        for i in range(len(bucket) - 1, 0, -1):
            for num in bucket[i]:
                res.append(num)

                if len(res) == k:
                    return res