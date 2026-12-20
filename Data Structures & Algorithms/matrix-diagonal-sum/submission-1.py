class Solution:
    def diagonalSum(self, mat: List[List[int]]) -> int:
        n = len(mat)
        diag = 0

        for i in range(n):
            diag += mat[i][i]             # Primary diagonal
            diag += mat[i][n - 1 - i]     # Secondary diagonal

        if n % 2 != 0:
            diag -= mat[n // 2][n // 2]

        return diag