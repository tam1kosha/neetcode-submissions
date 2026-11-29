class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        m, n = len(matrix), len(matrix[0])
        dp = [[int(c) for c in row] for row in matrix]
        ans = 0
        for i in range(m):
            for j in range(n):
                if dp[i][j] != 0:
                    dp[i][j] = min(
                        dp[i - 1][j] if i > 0 else 0,
                        dp[i][j - 1] if j > 0 else 0,
                        dp[i - 1][j - 1] if i > 0 and j > 0 else 0
                    ) + 1
                    ans = max(ans, dp[i][j])
        return ans ** 2

                
        