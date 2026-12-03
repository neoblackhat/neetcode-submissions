class Solution:
    def isValidSudoku(self, board: List[List[str]], _ord=ord, _range=range) -> bool:
        state = 0
        for r in _range(9):
            row = board[r]
            row_offset = r * 9
            box_row_offset = 162 + ((r // 3) * 3) * 9
            
            for c in _range(9):
                val = row[c]
                if val == ".":
                    continue
                
                digit = _ord(val) - 49
                mask = (
                    (1 << (row_offset + digit))
                    | (1 << (81 + c * 9 + digit))
                    | (1 << (box_row_offset + (c // 3) * 9 + digit))
                )
                if state & mask:
                    return False
                state |= mask
                
        return True
        