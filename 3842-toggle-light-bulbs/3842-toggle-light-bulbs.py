class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:

        mp = Counter(bulbs)

        on = []
        for i in mp:
            if mp[i]%2:
                on.append(i)
        return sorted(on)
        