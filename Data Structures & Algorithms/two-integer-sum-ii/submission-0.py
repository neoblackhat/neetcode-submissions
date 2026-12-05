from bisect import bisect_left, bisect_right
class Solution:
    def twoSum(self, numbers: List[int], target: int, 
        _bisect_left=bisect_left, 
        _bisect_right=bisect_right) -> List[int]:
        left = 0
        right = len(numbers) - 1
        
        while left < right:
            s = numbers[left] + numbers[right]
            if s == target:
                return [left + 1, right + 1]
            elif s < target:
                left = _bisect_left(numbers, target - numbers[right], left + 1, right)
            else:
                right = _bisect_right(numbers, target - numbers[left], left + 1, right) - 1
        