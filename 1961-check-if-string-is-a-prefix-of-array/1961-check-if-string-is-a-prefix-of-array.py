class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        curr = ""
        idx = 0
        while len(curr) < len(s) and idx<len(words):
            curr += words[idx]
            if curr == s:
                return True
            idx+=1
        return curr == s