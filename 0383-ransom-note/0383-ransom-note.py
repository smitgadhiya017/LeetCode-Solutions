class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        freq = {}

        for ch in magazine:
            if ch not in freq:
                freq[ch] = 1
            else:
                freq[ch] += 1

        for ch in ransomNote:
            if ch in freq:
                freq[ch] -= 1

                if freq[ch] == 0:
                    freq.pop(ch)
            else:
                return False

        return True