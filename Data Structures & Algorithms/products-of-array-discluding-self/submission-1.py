
class Solution:
    def productExceptSelf(self, nums: List[int],_len=len, _range=range) -> List[int]:
        n = _len(nums)
        res = [1] * n
        prefix = 1
        for i in _range(n):
            res[i] = prefix
            prefix *= nums[i]
        suffix = 1
        for i in _range(n - 1, -1, -1):
            res[i] *= suffix
            suffix *= nums[i]
            
        return res
        