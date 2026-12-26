class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq = {}
        for i in bulbs:
            if i not in freq:
                freq[i] = 1
            else:
                freq[i] += 1
        
        ans = []
        for n,c in freq.items():
            if c % 2 == 1:
                ans.append(n)

        return sorted(ans)