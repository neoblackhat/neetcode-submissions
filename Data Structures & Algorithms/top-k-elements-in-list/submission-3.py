from collections import Counter
from heapq import nlargest

class Solution:
    def topKFrequent(self, nums: List[int], k: int,  _counter=Counter, 
        _nlargest=nlargest) -> List[int]:
        count = _counter(nums)
        return _nlargest(k, count, key=count.get)
              