class Solution:
    def secondHighest(self, s: str) -> int:
        digits = [0] * 10
        for i in s:
            if i.isdigit():
                digits[int(i)] += 1
        cnt = 0
        for i in range(9,-1,-1):
            if digits[i] and cnt == 1:
                return i
            if digits[i]:
                cnt += 1
        return -1


        # l1 = -1
        # l2 = -1
        # for i in s:
        #     if i.isdigit():
        #         digit = int(i)
        #         if l1 < digit:
        #             if l1 != -1:
        #                 l2 = l1 
        #             l1 = digit
        #         elif l2 < digit and digit != l1:
        #             l2 = digit
        # return l2
        