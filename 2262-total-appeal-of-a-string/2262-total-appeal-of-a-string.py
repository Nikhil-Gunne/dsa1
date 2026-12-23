class Solution:
    def appealSum(self, s: str) -> int:


        lastSeen = [-1] * 26
        appeal = 0
        n = len(s)
        for i in range(n):
            idx = lastSeen[ord(s[i])-97] 
            appeal += (i - idx) * (n-i)
            lastSeen[ord(s[i])-97] = i
        return appeal
