class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if matrix[-1][-1] < target:
            return False

        n = len(matrix)
        m = len(matrix[0])
        ligne = 0

        while matrix[ligne][-1] < target and ligne < n:
            ligne += 1

        for j in range(m):
            if matrix[ligne][j] == target:
                return True
            elif matrix[ligne][j] > target:
                return False
        return False
            
