class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        def sum_of_mins(arr: list[int]) -> int:
            # Each stack item is (value, number of start positions whose
            # subarray minimum, ending at the current index, equals value).
            stack = []
            current = 0  # sum of minimums of all subarrays ending at previous index
            total = 0

            for x in arr:
                count = 1  # subarray starting at this position
                while stack and stack[-1][0] >= x:
                    value, c = stack.pop()
                    current -= value * c
                    count += c
                stack.append((x, count))
                current += x * count
                total += current

            return total

        # max(subarray) = -min(-subarray)
        sum_of_maxs = -sum_of_mins([-x for x in nums])
        return sum_of_maxs - sum_of_mins(nums)
