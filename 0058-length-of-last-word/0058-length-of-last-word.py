class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        s1 = s.strip()
        n = len(s1)
        c = 0
        for i in range(n-1, -1, -1):
            if s1[i] != ' ':
                c += 1
            else:
                break

        return c