import heapq

class Solution:
    def maxStarSum(self, vals: List[int], edges: List[List[int]], k: int) -> int:
        n = len(vals)
        maxSum = float('-inf')

        graph = [[] for _ in range(n)]

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        for i in range(n):
            pq = []
            total = vals[i]

            for nb in graph[i]:
                v = vals[nb]

                if v <= 0 or k == 0:
                    continue

                heapq.heappush(pq, v)
                total += v

                if len(pq) > k:
                    total -= heapq.heappop(pq)

            maxSum = max(maxSum, total)

        return maxSum
