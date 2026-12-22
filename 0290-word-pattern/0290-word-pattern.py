class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        s1 = s.split()
        if len(s1) != len(pattern):
            return False
        map_p = {}
        map_s = {}

        for i in range(len(pattern)):
            ch1 = pattern[i]
            ch2 = s1[i]

            if ch1 in map_p and map_p[ch1] != ch2:
                return False

            if ch2 in map_s and map_s[ch2] != ch1:
                return False

            map_p[ch1] = ch2
            map_s[ch2] = ch1

        return True