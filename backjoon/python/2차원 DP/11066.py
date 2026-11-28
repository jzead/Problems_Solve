import sys
T = int(input())

for _ in range(T):
    K = int(input())
    arr = list(map(int,input().split()))
    DP = [[float('inf')]*K for i in range(K+2)]
    def cal(i,j):
        dp_value = DP[j][j+i]
        for c in range(i,j):
            dp_value = min(dp_value, DP[j][c]+DP[c+1][i+j])

        return dp_value

    for i in range(K):
        DP[i][i] = arr[i]

    for i in range(1,K):
        for j in range(K):
            if i+j<K:
                DP[j][j+i] = cal(i,j)

    print(DP)