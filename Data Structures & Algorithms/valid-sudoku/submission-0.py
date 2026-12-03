class Solution:
    def isValidSudoku(self, board: List[List[str]], _ord=ord, _range=range) -> bool:
        rows = [0] * 9
        cols = [0] * 9
        boxes = [0] * 9
        for r in _range(9):
            row = board[r]  
            box_row = (r // 3) * 3  
            
            for c in _range(9):
                val = row[c]
                if val == ".":
                    continue
                
                bit = 1 << (_ord(val) - 49)
                box_idx = box_row + (c // 3)
                
                if (rows[r] & bit) or (cols[c] & bit) or (boxes[box_idx] & bit):
                    return False
                
                rows[r] |= bit
                cols[c] |= bit
                boxes[box_idx] |= bit
                
        return True
        