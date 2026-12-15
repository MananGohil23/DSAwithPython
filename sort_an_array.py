class Solution:
    def merge(self, arr: list[int]) -> list[int]:
        if len(arr) <= 1:
            return arr

        mid = len(arr) // 2
        arr1 = self.merge(arr[:mid])
        arr2 = self.merge(arr[mid:])

        result = []
        i = 0
        j = 0

        while i < len(arr1) and j < len(arr2):
            if arr1[i] < arr2[j]:
                result.append(arr1[i])
                i += 1
            else:
                result.append(arr2[j])
                j += 1

        result.extend(arr1[i:])
        result.extend(arr2[j:])

        return result

    def sortArray(self, nums: list[int]) -> list[int]:
        return self.merge(nums)
