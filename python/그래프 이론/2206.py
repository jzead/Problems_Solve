import sys
from collections import deque

input = sys.stdin.readline

def broken_bfs(nx, ny, dist, queue, visited):
    if visited[ny][nx][1] == 0:
        visited[ny][nx][1] = dist + 1
        queue.append((nx, ny, 1))


def bfs(board, n, m):
    visited = [[[0, 0] for _ in range(m)] for _ in range(n)]
    queue = deque([(0, 0, 0)])
    visited[0][0][0] = 1
    answer = -1

    while queue and answer == -1:
        x, y, broken = queue.popleft()
        dist = visited[y][x][broken]

        if x == m - 1 and y == n - 1:
            answer = dist
            break

        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx = x + dx
            ny = y + dy

            if not (0 <= nx < m and 0 <= ny < n):
                continue

            if board[ny][nx] == '0' and visited[ny][nx][broken] == 0:
                visited[ny][nx][broken] = dist + 1
                queue.append((nx, ny, broken))
            elif board[ny][nx] == '1' and broken == 0:
                broken_bfs(nx, ny, dist, queue, visited)

    print(answer)


def solve():
    n, m = map(int, input().split())
    board = [list(input().strip()) for _ in range(n)]
    bfs(board, n, m)


solve()
