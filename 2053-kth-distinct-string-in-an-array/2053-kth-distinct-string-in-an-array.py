class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        cnt = Counter(arr)


        curr = 0
        for i in arr:
            if cnt[i] == 1:
                curr += 1
            if curr == k:
                return i
        return ""