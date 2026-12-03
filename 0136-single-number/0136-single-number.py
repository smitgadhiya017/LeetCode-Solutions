class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        # freq = {}

        # for i in nums:
        #     if i not in freq:
        #         freq[i] = 1
        #     else:
        #         freq[i] += 1

        # for n,c in freq.items():
        #     if c == 1:
        #         return n

        ans = set()

        for i in nums:
            if i in ans:
                ans.remove(i)
            else:
                ans.add(i)

        return ans.pop()