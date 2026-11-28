import sys
input = sys.stdin.readline

dance = list(map(int,input().split()))
dp = [[[float('inf')]*5 for _ in range(5)] for i in range(100001)]

now = 0
dp[0][dance[now]][0] = 2
dp[0][0][dance[now]] = 2
def move_cost(foot, target):
    if foot == 0:
        return 2
    elif abs(target-foot) == 2:
        return 4
    
    elif target == foot:
        return 1
    else:
        return 3
    
while dance[now+1] != 0:
    value = 0
        
    
    for i in range(5): # 이전 왼발

        for j in range(5): # 이전 오른발
            if dp[now][i][j] == float('inf'):
                continue

            if j != dance[now+1]: #왼발 움직임 (j 고정)
                dp[now+1][dance[now+1]][j] = min(dp[now+1][dance[now+1]][j], dp[now][i][j] + move_cost(i,dance[now+1]))

            if i != dance[now+1]: #오른발 움직임 (i 고정)
                dp[now+1][i][dance[now+1]] = min(dp[now+1][i][dance[now+1]],dp[now][i][j] + move_cost(j,dance[now+1]))


    now += 1

ans = float('inf')
for i in dp[now]:
    for j in i:
        ans = min(ans,j)

print(ans)