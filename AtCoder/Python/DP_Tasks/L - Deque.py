import sys

input = sys.stdin.readline

n = int(input())
a = list(map(int, input().split()))

# dp[l][r]는 남은 구간 a[l:r+1]에서
# 현재 차례인 사람의 점수 - 상대 점수의 최댓값
dp = [[0] * n for _ in range(n)]

# 숫자가 하나 남으면 현재 차례인 사람이 그 숫자를 가져간다.
for i in range(n):
    dp[i][i] = a[i]

# 구간 길이가 짧은 것부터 계산한다.
for length in range(2, n + 1):
    for left in range(n - length + 1):
        right = left + length - 1

        # 한쪽 숫자를 가져간 뒤에는 상대 차례이므로
        # 상대 관점의 점수 차를 뺀다.
        dp[left][right] = max(
            a[left] - dp[left + 1][right],
            a[right] - dp[left][right - 1]
        )

print(dp[0][n - 1])

for i in dp:
    print(*i)

