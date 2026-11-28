n, m = map(int, input().split())

board = [input().strip() for _ in range(n)]

dp = [[0] * (m+1) for _ in range(n+1)]

mod = 10**9 + 7

dp[1][1] = 1

for y in range(1, n+1):
    for x in range(1, m+1):

        if board[y-1][x-1] == '#':
            continue

        if y == 1 and x == 1:
            continue

        dp[y][x] = (dp[y-1][x] + dp[y][x-1]) % mod

print(dp[n][m])