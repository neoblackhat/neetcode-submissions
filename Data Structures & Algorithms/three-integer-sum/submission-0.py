from bisect import bisect_left, bisect_right
from collections import Counter


class Solution:
    def threeSum(self, nums: List[int], _Counter=Counter, 
        _bisect_left=bisect_left, 
        _bisect_right=bisect_right,
        _sorted=sorted,
        _len=len) -> List[List[int]]:
        count = _Counter(nums)
        keys = _sorted(count)
        n = _len(keys)
        
        res = []
        append = res.append
        if count[0] >= 3:
            append([0, 0, 0])
        for x, freq in count.items():
            if freq >= 2 and x != 0:
                target = -2 * x
                if target in count:
                    append([x, x, target])
        zero_idx = _bisect_left(keys, 0)
        max_val = keys[-1] if n else 0
        for i in range(zero_idx):
            x = keys[i]
            min_y = -x - max_val
            start = _bisect_left(keys, min_y, i + 1, n)
            max_y = (-x - 1) >> 1
            end = _bisect_right(keys, max_y, start, n)
            for j in range(start, end):
                y = keys[j]
                z = -x - y
                if z in count:
                    append([x, y, z])

        return res
        