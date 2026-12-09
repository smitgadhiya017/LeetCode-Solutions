class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        n = len(nums)
        total = 0
        maxi = float('-inf')
        for i in range(k):
            total += nums[i]

        average = total / k

        maxi = max(maxi,average)
        l = 0
        r = k
        while r < n:
            total -= nums[l]
            total += nums[r]

            average = total / k
            maxi = max(maxi, average)
            l += 1
            r += 1
        return maxi