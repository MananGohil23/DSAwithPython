class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Mark coverage of existing bulbs
        for i, v in enumerate(lights):
            if v > 0:
                l = max(0, i - v)
                r = min(n - 1, i + v)
                diff[l] += 1
                diff[r + 1] -= 1

        # Determine visible positions
        visible = [False] * n
        active = 0

        for i in range(n):
            active += diff[i]
            visible[i] = active > 0

        # Greedily install additional bulbs
        ans = 0

        for i in range(n):
            if not visible[i]:
                pos = min(n - 1, i + 1)
                ans += 1

                l = max(0, pos - 1)
                r = min(n - 1, pos + 1)

                for j in range(l, r + 1):
                    visible[j] = True

        return ans