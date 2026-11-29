class Solution:
    def countBits(self, n: int) -> List[int]:
        ans = []
        for i in range(n + 1):
            res = 0
            curr = i
            while curr:
                curr &= (curr - 1)
                res += 1
            ans.append(res)
        return ans