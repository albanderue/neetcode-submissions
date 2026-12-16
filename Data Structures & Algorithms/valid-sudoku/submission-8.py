class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(len(board)):
            dic_col = {}
            for j in range(len(board[0])):
                if board[i][j] not in dic_col and board[i][j].isdigit():
                    dic_col[board[i][j]] = 1
                elif board[i][j] in dic_col and board[i][j].isdigit():
                    return False
        for j in range(len(board[0])):
            dic_lig = {}
            for i in range(len(board)):
                if board[i][j] not in dic_lig and board[i][j].isdigit():
                    dic_lig[board[i][j]] = 1
                elif board[i][j] in dic_lig and board[i][j].isdigit():
                    return False
        for i in range(1, 10, 3):
            for j in range(1, 10, 3):
                dic_car = {}
                for k in range(-1, 2):
                    for p in range(-1, 2):
                        if board[i+k][j+p] not in dic_car and board[i+k][j+p].isdigit():
                            dic_car[board[i+k][j+p]] = 1
                        elif board[i+k][j+p] in dic_car and board[i+k][j+p].isdigit():
                            return False
        return True

        