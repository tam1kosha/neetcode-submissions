class Solution:
    def numRollsToTarget(self, n: int, k: int, target: int) -> int:
        if n * k < target:
            return 0

        dp = {}

        def dfs(rolls, curr):
            if rolls < 0:
                return 0
            if rolls == 0:
                return 1 if curr == target else 0
            if (rolls, curr) in dp:
                return dp[(rolls, curr)]
            
            res = 0
            for outcome in range(1, k + 1):
                res += dfs(rolls - 1, curr + outcome)

            dp[(rolls, curr)] = res
            
            return dp[(rolls, curr)] % 1000000007

        return dfs(n, 0) 
