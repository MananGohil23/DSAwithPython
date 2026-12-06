class Solution:
    def minimumCost(self, nums: List[int]) -> int:
        n, cost = len(nums), lambda x : sum([abs(x-a) for a in nums])
        
        #1. Find median
        nums.sort()
        med = nums[n//2]
        left, right = med-1, med+1
        
        #2. leftmostPal(med)
        while str(left) != str(left)[::-1]:
            left -= 1

        #3. rightmostPal(med)
        while str(right) != str(right)[::-1]:
            right += 1
        
        res = [left, right]

        #4. Add med to res if med is a palrome
        if str(med) == str(med)[::-1]:
            res.append(med)

        #5. find the minimum choice, based on what cost they generate
        best = min(res, key = cost)

        #6. return the cost of the best choice
        return cost(best)