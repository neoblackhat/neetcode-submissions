
class Solution:
    def twoSum(self, numbers: List[int], target: int,  _len=len) -> List[int]:
        left = 0
        right = _len(numbers) - 1
        val_l = numbers[left]
        val_r = numbers[right]
        while True:
            s = val_l + val_r
            if s == target:
                return [left + 1, right + 1]
            if s < target:
                left += 1
                val_l = numbers[left]
            else:
                right -= 1
                val_r = numbers[right]
        