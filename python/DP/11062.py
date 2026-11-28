## 골드 3
## atcoder deque와 같은 문제

import sys
input = sys.stdin.readline

t = int(input())

for _ in range(t):
    
    n = int(input())
    card = list(map(int,input().split()))

    #카드 배열에서 dp[왼쪽 끝][오른쪽 끝]을 의미함
    dp = [[0] * n for _ in range(n)]
    #dp 초기화
    for i in range(n):
        dp[i][i] = card[i]

    for length in range(2, n + 1):
        for left in range(n - length + 1):
            right = left + length - 1

            # 한쪽 숫자를 가져간 뒤에는 상대 차례이므로
            # 상대 관점의 점수 차를 뺀다.
            dp[left][right] = max(
                card[left] - dp[left + 1][right],
                card[right] - dp[left][right - 1]
            )

    #### 완성된 dp[0][n-1]의 값은 최적으로 했을 때의 근우 - 명우이므로 dp[0][n-1]+sum[card] = 근우 * 2 ####
    print((sum(card) + dp[0][n-1])//2)
        
