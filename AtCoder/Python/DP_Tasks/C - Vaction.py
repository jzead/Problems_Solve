
n = int(input())
dp = [[0,0,0] for _ in range(n+1)]
happy = [[0,0,0]]

for i in range(1,n+1):
    happy.append(list(map(int,input().split())))
    dp[i][0] = max(happy[i][0]+dp[i-1][1], happy[i][0]+dp[i-1][2])
    dp[i][1] = max(happy[i][1]+dp[i-1][0], happy[i][1]+dp[i-1][2])    
    dp[i][2] = max(happy[i][2]+dp[i-1][0], happy[i][2]+dp[i-1][1])
    
print(max(dp[n]))