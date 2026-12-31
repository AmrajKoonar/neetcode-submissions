class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        hashmap_one = {}
        hashmap_two = {}
        hashmap_three = {}

        # rule 1
        for col in range(len(board)):
            for row in range(len(board[col])):
                if board[row][col] not in hashmap_one and board[row][col] != ".":
                    hashmap_one[board[row][col]] = 1
                elif board[row][col] != ".":
                    return False
            hashmap_one.clear()

        # rule 2
        for row in range(len(board)):
            for col in range(len(board[row])):
                if board[row][col] not in hashmap_two and board[row][col] != ".":
                    hashmap_two[board[row][col]] = 1
                elif board[row][col] != ".":
                    return False
            hashmap_two.clear()

        # rule 3
        row_offset = 0
        col_offset = 0
        for i in range(9):
            for row in range(3):
                for col in range(3):
                    if board[row+row_offset][col+col_offset] not in hashmap_three and board[row+row_offset][col+col_offset] != ".":
                        hashmap_three[board[row+row_offset][col+col_offset]] = 1
                    elif board[row+row_offset][col+col_offset] != ".":
                        return False
            hashmap_three.clear()
            if i == 2 or i == 5:
                col_offset += 3
                row_offset = 0
            else:
                row_offset += 3
                
        return True
