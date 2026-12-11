class Solution:
    def setZeroes(self, matrix):
        rows = set()
        cols = set()
        
        m = len(matrix)
        n = len(matrix[0])
        
        # Step 1: 0 ekkada undo note chesuko
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 0:
                    rows.add(i)
                    cols.add(j)
        
        # Step 2: note chesukunna rows / cols ni 0 cheyu
        for i in range(m):
            for j in range(n):
                if i in rows or j in cols:
                    matrix[i][j] = 0