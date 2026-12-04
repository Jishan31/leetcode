class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        for i, chars in enumerate(zip(*strs)):
            if len(set(chars)) > 1:
                return strs[0][:i]
        return min(strs, key=len)