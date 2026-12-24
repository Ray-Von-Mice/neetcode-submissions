class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        arr = [0 for _ in range(26)]
        n, l, res = len(s), 0, -1
        for r in range(n):
            arr[ord(s[r]) - ord('A')] += 1
            # substring length r - l + 1, subs is the window
            # substring valid: substring - max freq char in substring <= k
            while (r - l + 1) - max(arr) > k:
                arr[ord(s[l]) - ord('A')] -= 1
                l += 1
            
            res = max(r - l + 1, res)

        return res