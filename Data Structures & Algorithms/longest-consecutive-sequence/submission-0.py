class Solution:
    def longestConsecutive(self, nums: List[int], _set=set, _sorted=sorted) -> int:
        if not nums:
            return 0
        unique_sorted = _sorted(_set(nums))
        
        best = 1
        curr = 1
        prev = unique_sorted[0]
        for x in unique_sorted[1:]:
            if x == prev + 1:
                curr += 1
            else:
                if curr > best:
                    best = curr
                curr = 1
            prev = x
            
        return best if best > curr else curr
        