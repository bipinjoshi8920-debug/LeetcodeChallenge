class Solution(object):
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * (n + 1)

        for i in range(n):
            v = lights[i]
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        result = 0
        covered = 0
        gap = 0

        for i in range(n):
            covered += diff[i]
            if covered > 0:
                result += (gap + 2) // 3
                gap = 0
            else:
                gap += 1

        return result + (gap + 2) // 3