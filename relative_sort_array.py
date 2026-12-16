from collections import Counter


class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:
        count = Counter(arr1)
        result = []

        # Elements present in arr2 come first, in arr2's order.
        for x in arr2:
            result.extend([x] * count[x])

        # The rest come afterwards in ascending order.
        in_arr2 = set(arr2)
        result.extend(sorted(x for x in arr1 if x not in in_arr2))

        return result
