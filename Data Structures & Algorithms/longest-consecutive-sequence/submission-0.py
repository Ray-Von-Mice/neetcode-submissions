class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 0 or n == 1:
            return n
        ms = set()
        for num in nums:
            ms.add(num)
        
        # seeking start of a sequence, start num - 1 not in set
        res = 1
        for num in ms:
            increment = 1
            if num - 1 not in ms:
                while num + increment in ms:
                    increment += 1
                res = max(res, increment)
                    
        return res