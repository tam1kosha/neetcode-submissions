class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        path = []
        l, r = 0, len(matrix[0]) - 1
        t, b = 0, len(matrix) - 1
        while l <= r and t <= b:
            if t == b:                      # one row left
                path.extend(matrix[t][l:r + 1])
                break
            if l == r:                      # one column left
                for i in range(t, b + 1):
                    path.append(matrix[i][l])
                break
            for i in range(l, r):
                path.append(matrix[t][i])
            
            for i in range(t, b):
                path.append(matrix[i][r])
            
            for i in range(r, l, -1):
                path.append(matrix[b][i])
            
            for i in range(b, t, -1):
                path.append(matrix[i][l])
            
            l += 1
            r -= 1
            t += 1
            b -= 1
        return path