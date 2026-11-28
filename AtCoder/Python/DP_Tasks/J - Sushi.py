import sys

input = sys.stdin.readline
sys.setrecursionlimit(5000)

n = int(input())
sushi = list(map(int, input().split()))

count = [0, 0, 0]
for x in sushi:
    count[x - 1] += 1

# -1은 아직 계산하지 않았다는 뜻
dp = [
    [[-1.0] * (n + 1) for _ in range(n + 1)]
    for _ in range(n + 1)
]
dp[0][0][0] = 0.0

def expected(one, two, three):
    if dp[one][two][three] != -1.0:
        return dp[one][two][three]

    s = one + two + three

    # 다음 초밥 하나를 먹기까지의 기댓값
    result = n / s

    # 먹은 뒤 남은 초밥을 전부 먹기까지의 기댓값
    if one > 0:
        result += (one / s) * expected(one - 1, two, three)

    if two > 0:
        result += (two / s) * expected(one + 1, two - 1, three)

    if three > 0:
        result += (three / s) * expected(one, two + 1, three - 1)

    dp[one][two][three] = result
    return result




print(expected(*count))



"""
다른 사람 코드

import sys

def main():
    data = list(map(int, sys.stdin.read().split()))
    if not data:
        return

    N = data[0]
    A = data[1:1 + N]

    x0 = A.count(1)
    y0 = A.count(2)
    # z0 = A.count(3)  # not directly needed for final lookup

    # dp for current and previous total number of non-empty dishes
    prev = [[0.0] * (N + 1) for _ in range(N + 1)]
    curr = [[0.0] * (N + 1) for _ in range(N + 1)]

    for s in range(1, N + 1):
        # s = x + y + z
        # Order: z increasing, then y increasing, so dependencies are already computed.
        for z in range(s + 1):
            max_y = s - z
            for y in range(max_y + 1):
                x = s - z - y

                val = float(N)

                if x > 0:
                    val += x * prev[x - 1][y]
                if y > 0:
                    val += y * curr[x + 1][y - 1]
                if z > 0:
                    val += z * curr[x][y + 1]

                curr[x][y] = val / s

        prev, curr = curr, prev

    print(prev[x0][y0])

if __name__ == "__main__":
    main()
"""


