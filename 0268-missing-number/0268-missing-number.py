class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        # n = len(nums)

        # expe_total = n * (n + 1) // 2
        # total = 0
        # for i in range(len(nums)):
        #     total += nums[i]

        # return expe_total - total

        ans = set(nums)
        for i in range(len(nums)+1):
            if i not in ans:
                return i