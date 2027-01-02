class Solution:
    def secondHighest(self, s: str) -> int:

        l1 = -1
        l2 = -1
        for i in s:
            if i.isdigit():
                digit = int(i)
                if l1 < digit:
                    if l1 != -1:
                        l2 = l1 
                    l1 = digit
                elif l2 < digit and digit != l1:
                    l2 = digit
        return l2
        