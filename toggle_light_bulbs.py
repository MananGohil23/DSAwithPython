class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        hm = {}
        for bulb in bulbs:
            hm[bulb] = hm.get(bulb, 0) + 1

        on = [x for x in hm.keys() if hm[x] % 2 != 0]

        return list(sorted(on))
