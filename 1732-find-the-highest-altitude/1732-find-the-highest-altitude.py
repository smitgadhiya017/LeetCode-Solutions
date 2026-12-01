class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        ans = 0
        maxi = float('-inf')
        for i in range(len(gain)):
            ans += gain[i]
            maxi = max(ans,maxi)

        if maxi < 0:
            return 0
        else:
            return maxi