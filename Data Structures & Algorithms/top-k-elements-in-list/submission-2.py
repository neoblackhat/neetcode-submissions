

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        get = count.get
        
        for n in nums:
            count[n] = get(n, 0) + 1
            
        n_len = len(nums)
        buckets = [[] for _ in range(n_len + 1)]
        
        for num, freq in count.items():
            buckets[freq].append(num)
            
        res = []
        extend = res.extend
        
        for i in range(n_len, 0, -1):
            if buckets[i]:
                extend(buckets[i])
                if len(res) >= k:
                    return res[:k]

              