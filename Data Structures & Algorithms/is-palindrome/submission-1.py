class Solution:
    def isPalindrome(self, s: str) -> bool:
        def isAlphNum(s: str) -> bool:
            return (ord('a') <= ord(s) <= ord('z')) \
            or (ord('A') <= ord(s) <= ord('Z')) \
            or (ord('0') <= ord(s) <= ord('9'))
        
        n = len(s)
        l, r = 0, n - 1
        while l < r:
            while not isAlphNum(s[l]) and l < r:
                l += 1
            while not isAlphNum(s[r]) and l < r:
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            l += 1
            r -= 1
        return True
