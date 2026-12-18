class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mp = defaultdict(int)
        for num in nums:
            mp[num] += 1
        
        arr = []
        # array of (frequence, number)
        for number, freq in mp.items():
            arr.append((freq, number))
        # sorted by frequence
        arr = sorted(arr, key=lambda x: x[0], reverse=True)

        result = []
        for pair in arr:
            result.append(pair[1])
            k -= 1
            if k == 0:
                break
        
        return result