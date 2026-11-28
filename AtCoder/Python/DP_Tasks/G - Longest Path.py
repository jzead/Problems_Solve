import sys
from collections import deque

input = sys.stdin.readline

n,m = map(int,input().split())
graph = [[] for _ in range(n+1)]
indegree = [0]*(n+1)

for _ in range(m):
    x,y = map(int,input().split())
    graph[x].append(y)
    
    indegree[y] += 1


q = deque()
dp = [0] * (n+1)

for i in range(1,n+1):
    if indegree[i] == 0:
        q.append(i)

while q:
    now = q.popleft()
    for i in graph[now]:
        indegree[i] -= 1
        dp[i] = max(dp[i],dp[now]+1)

        if indegree[i] == 0:
            q.append(i)


print(max(dp))

        
