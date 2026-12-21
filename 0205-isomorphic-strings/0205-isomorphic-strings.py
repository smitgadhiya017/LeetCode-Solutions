class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        map_s = {}
        map_t = {}

        for i in range(len(s)):
            ch1 = s[i]
            ch2 = t[i]

            if ch1 in map_s and map_s[ch1] != ch2:
                return False

            if ch2 in map_t and map_t[ch2] != ch1:
                return False

            map_s[ch1] = ch2
            map_t[ch2] = ch1

        return True
        