class Solution:
    def findDegrees(self, matrix: list[list[int]]) -> list[int]:
        res = [0] * len(matrix)

        for mat in matrix:
            for i in range(len(mat)):
                if mat[i] == 1:
                    res[i] = res[i] + 1
        
        return res