class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mp = defaultdict(int)
        for num in nums:
            mp[num] += 1
        
        arr = [[] for _ in range(len(nums) + 1)]
        # array[frequence] of [numbers]
        # 1, 1, 3, 3, 3, 3 -> arr[4] =[3], arr[2] = [1]
        for number, freq in mp.items():
            arr[freq].append(number)
        
        result = []
        for i in range(len(arr) - 1, 0, -1):
            for nm in arr[i]:
                result.append(nm)
                k -= 1
                if k == 0:
                    return result
        
        return result