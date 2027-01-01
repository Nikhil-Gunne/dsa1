class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        
        n = len(edges)
        edgesCnt = [0] * (n+1)
        for u,v in edges:
            edgesCnt[u-1] += 1
            edgesCnt[v-1] += 1
        # print(edgesCnt)
        for i in range(n+1):
            if edgesCnt[i] == n:
                return i+1
        