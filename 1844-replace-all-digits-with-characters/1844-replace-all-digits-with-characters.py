class Solution:
    def replaceDigits(self, s: str) -> str:
        res = ''
        n = len(s)
        for i in range(n):
            if i%2==0:
                res+=s[i]
            else:
                res += chr(ord(s[i-1])+int(s[i]))
        return res


        