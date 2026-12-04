class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        # n = len(nums)
        # total = sum(nums)
        # expected_total = n * (n + 1) // 2
        # return expected_total - total

        nums.sort()

        l = 0
        r = len(nums) - 1

        while l <= r:
            mid = (l + r) // 2

            if nums[mid] == mid:
                l = mid + 1
            else:
                r = mid - 1

        return l