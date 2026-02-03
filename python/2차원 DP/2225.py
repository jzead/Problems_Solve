#############################
########## 날먹 코드 ########
############################

"""
import math
import sys
input = sys.stdin.readline


N,K = map(int,input().split())

ans = math.factorial(N+K-1)//(math.factorial(N)*math.factorial(K-1))
print(ans%1000000000)
"""

########################
######## DP 코드 #######
########################

N,K = map(int,input().split())
dp = [[0]*(N+1) for _ in range(K+1)]

dp[1] = [1] * (N+1)

for i in range(2,K+1):
    for j in range(N+1):
        dp[i][j] = (dp[i-1][j] + dp[i][j-1])%1000000000

print(dp[K][N])
    



