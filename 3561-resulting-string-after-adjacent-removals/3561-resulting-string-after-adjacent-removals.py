class Solution:
    def resultingString(self, s: str) -> str:
        st = []

        for i in s:
            if st and (ord(st[-1]) - ord(i)) % 26 in (1, 25):
                st.pop()
            else:
                st.append(i)

        return "".join(st)