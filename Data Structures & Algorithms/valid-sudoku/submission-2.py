class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
      
        for i in range(len(board)):
            row = board[i]
            if self.hasDuplicates(row):

                return False
            column = []
            for j in range(len(board[i])):
                column.append(board[j][i])
            if self.hasDuplicates(column):

                return False
        
        for i in range(0, 7, 3):
            sub_box = []
            for j in range(0, 7, 3):
                sub_box.append(board[i][j])
                sub_box.append(board[i][j+1])
                sub_box.append(board[i][j+2])

                sub_box.append(board[i+1][j])
                sub_box.append(board[i+1][j+1])
                sub_box.append(board[i+1][j+2])

                sub_box.append(board[i+2][j])
                sub_box.append(board[i+2][j+1])
                sub_box.append(board[i+2][j+2])
                
                if self.hasDuplicates(sub_box):
                    return False
                sub_box = []
        return True

    
    def hasDuplicates(self, lst):
        seen = set()
        for item in lst:
            if item == ".":
                continue
            if item in seen:
                print(item)
                return True
            else:
                seen.add(item)
        return False