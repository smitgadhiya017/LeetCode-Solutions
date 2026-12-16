class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq = {}

        for num in nums:
            if num not in freq:
                freq[num] = 1
            else:
                freq[num] += 1

        ans = sorted(freq.items(), key=lambda x: x[1], reverse=True)

        return [x[0] for x in ans[:k]]