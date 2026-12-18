class Solution:
    def firstUniqChar(self, s: str) -> int:
        freq = {}
        for ch in range(len(s)):
            if s[ch] not in freq:
                freq[s[ch]] = 1
            else:
                freq[s[ch]] += 1

        for n,c in freq.items():
            if c == 1:
                for i in range(len(s)):
                    if n == s[i]:
                        return i
        return -1
