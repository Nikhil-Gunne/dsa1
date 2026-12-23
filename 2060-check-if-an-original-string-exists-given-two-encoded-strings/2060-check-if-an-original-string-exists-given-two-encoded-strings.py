class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n = len(s1)
        m = len(s2)
        dp = {}

        def solve(i,j,diff):
            if i == n and j == m:
                return diff == 0
            
            if (i,j,diff) in dp:
                return dp[(i,j,diff)]
            
            if i < n and s1[i].isdigit():
                curr = 0
                for k in range(i,min(n,i+3)):
                    if s1[k].isdigit():
                        curr = curr * 10 + int(s1[k])
                    else:
                        break
                    if solve(k+1,j,diff +curr):
                        dp[(i,j,diff)] = True
                        return dp[(i,j,diff)]
            
            if j < m and s2[j].isdigit():
                curr = 0
                for k in range(j,min(m,j+3)):
                    if s2[k].isdigit():
                        curr = curr * 10 + int(s2[k])
                    else:
                        break
                    if solve(i,k+1,diff-curr):
                        dp[(i,j,diff)] = True
                        return dp[(i,j,diff)]

            if diff > 0 and j < m and s2[j].isalpha():
                if solve(i,j+1,diff-1):
                    dp[(i,j,diff)] = True
                    return dp[(i,j,diff)]
            
            if diff < 0 and i < n and s1[i].isalpha():
                if solve(i+1,j,diff+1):
                    dp[(i,j,diff)] = True
                    return dp[(i,j,diff)]
            

            if diff == 0 and  i < n and j<m and s1[i] == s2[j]:
                if solve(i+1,j+1,diff):
                    dp[(i,j,diff)] = True
                    return dp[(i,j,diff)]
            
            dp[(i,j,diff)] = False
            return dp[(i,j,diff)]
        return solve(0,0,0)
            