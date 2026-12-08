class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        ans = defaultdict(list)

        for word in strs:
            key = "".join(sorted(word))
            ans[key].append(word)

        return ans.values()