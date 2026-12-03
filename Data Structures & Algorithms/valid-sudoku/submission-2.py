class Solution:
    def isValidSudoku(self, board: List[List[str]], _ord=ord, _range=range) -> bool:
        state = 0
        for r in _range(9):
            row = board[r]
            row_bit = 1 << (r * 9)
            box_row_base = 162 + (r // 3) * 27
            
            for c in _range(9):
                val = row[c]
                if val == ".":
                    continue
                
                pos_mask = row_bit | (1 << (81 + c * 9)) | (1 << (box_row_base + (c // 3) * 9))
                mask = pos_mask << (_ord(val) - 49)
                
                if state & mask:
                    return False
                
                state |= mask
                
        return True
        