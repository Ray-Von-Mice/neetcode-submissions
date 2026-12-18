class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        oz, mulz = False, False
        zcnt, multi = 0, 1
        for num in nums:
            if num == 0:
                zcnt += 1
                oz = True
                multi *= 1
                if zcnt > 1:
                    multi = 0
                    mulz = True
                    break
            else:
                multi *= num
        
        res = []
        # multi zeros
        if mulz == True:
            return [0] * len(nums)
        # one zero
        elif oz == True and mulz == False:
            for i in range(len(nums)):
                if nums[i] == 0:
                    res.append(multi)
                else:
                    res.append(0)
        else:
            for i in range(len(nums)):
                res.append(multi // nums[i])
        
        return res
            
            
            