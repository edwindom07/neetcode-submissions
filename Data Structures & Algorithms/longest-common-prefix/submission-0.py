class Solution:
    def local_lcp(self, str1: str, str2: str):
        # moves in O(n) time
        tmp = 0
        n = min(len(str1), len(str2))
        while tmp < n:
            if str1[tmp] != str2[tmp]:
                break
            tmp += 1
        return str1[:tmp] if tmp != 0 else ""

    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""
        if len(strs) == 1:
            return strs[0]
        
        common = strs[0]
        for word in strs:
            common = self.local_lcp(common, word)
            if common == "":
                return ""
        return common
        