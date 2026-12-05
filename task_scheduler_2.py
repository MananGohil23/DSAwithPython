class Solution:
    def taskSchedulerII(self, tasks: list[int], space: int) -> int:
        last_done = {}
        day = 0
        for task in tasks:
            day += 1
            # If the same task ran too recently, fast-forward to the first legal day.
            if task in last_done and day - last_done[task] <= space:
                day = last_done[task] + space + 1
            last_done[task] = day
        return day
