class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        total = sum(nums)
        expected_total = n * (n + 1) // 2
        return expected_total - total