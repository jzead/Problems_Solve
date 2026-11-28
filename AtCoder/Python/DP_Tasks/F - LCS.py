import sys
input = sys.stdin.readline

s = input().strip()
t = input().strip()

dp = [[0]*(len(s)+1) for _ in range(len(t)+1)]
ans = []
for i in range(1,len(t)+1):
    for j in range(1,len(s)+1):

        if t[i-1] == s[j-1]:
            dp[i][j] = dp[i-1][j-1]+1
            
        else:
            dp[i][j] = max(dp[i-1][j],dp[i][j-1])

## ans ##
i = len(t)
j = len(s)
ans = []

while i > 0 and j > 0:
    if t[i-1] == s[j-1]:
        ans.append(t[i-1])
        i -= 1
        j -= 1

    else:
        if dp[i-1][j] > dp[i][j-1]:
            i -= 1
        else:
            j -= 1

ans.reverse()
print(''.join(ans))