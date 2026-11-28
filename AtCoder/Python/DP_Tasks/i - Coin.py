n = int(input())
probabilty = list(map(float,input().split()))

dp = [0]*(n+1)

dp[0] = probabilty[0]
dp[1] = 1-probabilty[0]

for i in range(2,n+1):
    for j in range(i,0,-1):
        dp[j] = dp[j]*probabilty[i-1]+dp[j-1]*(1-probabilty[i-1])

    dp[0] *= probabilty[i-1]

ans = 0
for i in range((n//2)+1):
    ans += dp[i]

print(ans)