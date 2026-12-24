class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if len(s) == 0:
            return True
        lst = []
        j = 0
        for i in range(len(t)):
            if s[j] == t[i]:
                lst.append(t[i])
                j += 1

                if j == len(s):
                    break

        return s == "".join(lst)