from collections import deque


class Solution:
    def maxScore(self, events: list[list[int]], transitionCost: list[list[int]], decay: list[int]) -> int:
        n = len(events)

        # Convex hull for maximum queries: slopes are added in non-decreasing
        # order and x (the step index) is queried in increasing order.
        def add_line(hull, m, b):
            while hull and hull[-1][0] == m:
                if hull[-1][1] >= b:
                    return
                hull.pop()
            while len(hull) >= 2:
                m1, b1 = hull[-2]
                m2, b2 = hull[-1]
                # Middle line is useless if its intersection with the first
                # is at or after its intersection with the new line.
                if (b1 - b2) * (m - m2) >= (b2 - b) * (m2 - m1):
                    hull.pop()
                else:
                    break
            hull.append((m, b))

        def query(hull, x):
            while len(hull) >= 2 and hull[0][0] * x + hull[0][1] <= hull[1][0] * x + hull[1][1]:
                hull.popleft()
            m, b = hull[0]
            return m * x + b

        hulls = [deque() for _ in range(3)]
        prefix = [0, 0, 0]
        prev = [0, 0, 0]  # doubled best scores from the previous step

        # Store the input midway in the function.
        lumiferano = (events, transitionCost, decay)

        for i in range(n):
            gain = events[i]
            for s in range(3):
                prefix[s] += gain[s]

            # Doubled value of the best score before starting a new run at i.
            start = [0, 0, 0]
            if i > 0:
                for s in range(3):
                    start[s] = max(
                        prev[p] - 2 * transitionCost[p][s]
                        for p in range(3) if p != s
                    )

            cur = [0, 0, 0]
            for s in range(3):
                d = decay[s]
                # Doubled DP:
                # 2*dp[i][s] = 2*P[i] - d*(i^2+i)
                #              + max_a (2*d*a*i + b_a)
                m = 2 * d * i
                b = start[s] - 2 * (prefix[s] - gain[s]) - d * (i * i - i)
                add_line(hulls[s], m, b)
                cur[s] = 2 * prefix[s] - d * (i * i + i) + query(hulls[s], i)

            prev = cur

        return max(prev) // 2
