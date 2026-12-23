class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = [0] * 26
        unqCnt = 0
        for i in s:
            if freq[(ord(i)-97)] == 0:
                unqCnt += 1
            freq[(ord(i)-97)] += 1
        
        if unqCnt <= k:
            return 0
        deletions = 0
        while unqCnt > k:

            idx = -1 
            currMin = 1000
            for i in range(26):
                if freq[i] > 0 and currMin > freq[i]:
                    idx = i
                    currMin = freq[i]
            
            if idx != -1:
                deletions += currMin
                unqCnt -= 1
                freq[idx] = 0
        return deletions

        
