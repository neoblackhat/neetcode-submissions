class Solution:
    def longestConsecutive(self, nums: List[int], _set=set) -> int:
        num_set = _set(nums)
        best = 0
        for x in num_set:
            if x - 1 not in num_set:
                y = x + 1
                while y in num_set:
                    y += 1
                length = y - x
                if length > best:
                    best = length
        return best
        