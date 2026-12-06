
from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:

        graph = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)
        nodes = set()

        for s, e in pairs:
            graph[s].append(e)
            indegree[e] += 1
            outdegree[s] += 1
            nodes.add(s)
            nodes.add(e)

        startPoint = pairs[0][0]

        for node in nodes:
            if outdegree[node] - indegree[node] == 1:
                startPoint = node
                break

        path = []

        def dfs(node):
            while graph[node]:
                child = graph[node].pop()
                dfs(child)

            path.append(node)

        dfs(startPoint)

        path.reverse()

        return [
            [path[i], path[i + 1]]
            for i in range(len(path) - 1)
        ]
