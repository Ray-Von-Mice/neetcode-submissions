class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        if n == 0 or n == 1:
            return n
        left, right, maxStrL = 0, 0, 0
        nonDup = set()
        for right in range(n):
            while s[right] in nonDup:
                nonDup.remove(s[left])
                left += 1
            nonDup.add(s[right])
            maxStrL = max(right - left + 1, maxStrL)
        return maxStrL