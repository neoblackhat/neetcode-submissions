from itertools import accumulate
from operator import mul

class Solution:
    def productExceptSelf(self, nums: List[int],_accumulate=accumulate, 
        _mul=mul, 
        _len=len) -> List[int]:
        n = _len(nums)
        res = list(_accumulate(nums, _mul, initial=1))[:n]
        suffix = 1
        for i in range(n - 1, -1, -1):
            res[i] *= suffix
            suffix *= nums[i]
            
        return res
        