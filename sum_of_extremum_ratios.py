class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        def solve(lo: int, hi: int) -> float:
            if lo == hi:
                return 1.0  # single element: max / min = x / x = 1

            mid = (lo + hi) // 2
            total = solve(lo, mid) + solve(mid + 1, hi)

            # Runs extending left from mid: A[t] = max, a[t] = min
            # (A is non-decreasing, a is non-increasing as t grows).
            A, a = [], []
            mx, mn = float("-inf"), float("inf")
            for i in range(mid, lo - 1, -1):
                x = nums[i]
                if x > mx:
                    mx = x
                if x < mn:
                    mn = x
                A.append(mx)
                a.append(mn)

            # Runs extending right from mid + 1: B[u] = max, b[u] = min.
            B, b = [], []
            mx, mn = float("-inf"), float("inf")
            for i in range(mid + 1, hi + 1):
                x = nums[i]
                if x > mx:
                    mx = x
                if x < mn:
                    mn = x
                B.append(mx)
                b.append(mn)

            R = len(B)
            pref_inv_b = [0.0] * (R + 1)
            pref_B = [0.0] * (R + 1)
            pref_ratio = [0.0] * (R + 1)
            for u in range(R):
                pref_inv_b[u + 1] = pref_inv_b[u] + 1.0 / b[u]
                pref_B[u + 1] = pref_B[u] + B[u]
                pref_ratio[u + 1] = pref_ratio[u] + B[u] / b[u]

            p = -1  # last u with B[u] <= A[t]
            q = -1  # last u with b[u] >= a[t]
            for t in range(len(A)):
                while p + 1 < R and B[p + 1] <= A[t]:
                    p += 1
                while q + 1 < R and b[q + 1] >= a[t]:
                    q += 1

                # max and min both from the left side.
                both_left = min(p, q)
                if both_left >= 0:
                    total += (both_left + 1) * (A[t] / a[t])

                if q < p:
                    # max from left, min from right: sum A[t] / b[u].
                    total += A[t] * (pref_inv_b[p + 1] - pref_inv_b[q + 1])
                elif p < q:
                    # max from right, min from left: sum B[u] / a[t].
                    total += (pref_B[q + 1] - pref_B[p + 1]) / a[t]

                # max and min both from the right side.
                start = max(p, q) + 1
                if start < R:
                    total += pref_ratio[R] - pref_ratio[start]

            return total

        return solve(0, len(nums) - 1)
