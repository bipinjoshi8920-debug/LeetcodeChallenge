import numpy as np

class Solution(object):
    def maxProfit(self, n, edges, score):
        need = [0] * n
        for u, v in edges:
            need[v] |= 1 << u

        size = 1 << n
        count = np.zeros(1, dtype=np.int8)
        for _ in range(n):
            count = np.concatenate((count, count + 1))

        dp = np.full(size, -1, dtype=np.int64)
        dp[0] = 0

        for k in range(n):
            masks = np.flatnonzero((count == k) & (dp >= 0))
            for v in range(n):
                bit = 1 << v
                ok = ((masks & bit) == 0) & ((masks & need[v]) == need[v])
                m = masks[ok]
                new = m | bit
                dp[new] = np.maximum(dp[new], dp[m] + score[v] * (k + 1))

        return int(dp[size - 1])