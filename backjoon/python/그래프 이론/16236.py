import sys
from collections import deque


input = sys.stdin.readline

N = int(input())  # 공간 크기(N x N)
board = [list(map(int, input().split())) for _ in range(N)]  # 공간 상태(물고기 크기/0/상어 시작 9)


def bfs(start_x, start_y, size):
    # start_x, start_y: 현재 상어 위치(x, y), size: 현재 상어 크기
    dist = [[-1] * N for _ in range(N)]  # 시작점에서 각 칸까지 최단 거리(-1은 미방문)
    queue = deque([(start_x, start_y)])  # BFS 탐색 큐
    dist[start_y][start_x] = 0  # 시작 칸 거리 0

    min_dist = -1  # 먹을 수 있는 물고기 중 최소 거리
    candidates = []  # 최소 거리 물고기 후보 좌표 목록[(y, x), ...]

    while queue:
        x, y = queue.popleft()  # 현재 탐색 중인 좌표
        cur_dist = dist[y][x]  # 현재 좌표까지 거리

        # 이미 최소 거리 물고기를 찾았다면 더 먼 거리 탐색은 중단
        if min_dist != -1 and cur_dist > min_dist:
            break

        for dx, dy in ((0, -1), (-1, 0), (1, 0), (0, 1)):  # 위, 왼쪽, 오른쪽, 아래
            nx = x + dx  # 다음 x 좌표
            ny = y + dy  # 다음 y 좌표

            if not (0 <= nx < N and 0 <= ny < N):
                continue
            if dist[ny][nx] != -1:
                continue
            # 상어보다 큰 물고기 칸은 지나갈 수 없음
            if board[ny][nx] > size:
                continue

            dist[ny][nx] = cur_dist + 1  # 다음 칸 거리 기록

            if 0 < board[ny][nx] < size:
                # 먹을 수 있는 물고기 발견
                if min_dist == -1:
                    min_dist = cur_dist + 1
                if cur_dist + 1 == min_dist:
                    candidates.append((ny, nx))
            else:
                # 빈칸 또는 같은 크기 물고기 칸은 이동 가능(먹지는 못함)
                queue.append((nx, ny))

    if not candidates:
        # 더 이상 먹을 수 있는 물고기가 없음
        return -1, -1, -1

    candidates.sort()  # y 오름차순 -> x 오름차순(가장 위, 가장 왼쪽 우선)
    target_y, target_x = candidates[0]  # 최종 선택된 물고기 좌표
    return target_x, target_y, min_dist


# 상어 시작 위치를 찾고 해당 칸은 빈칸으로 변경
shark_x = shark_y = -1  # 상어 현재 위치(x, y)
for i in range(N):  # 행 인덱스
    for j in range(N):  # 열 인덱스
        if board[i][j] == 9:
            shark_y, shark_x = i, j
            board[i][j] = 0
            break
    if shark_x != -1:
        break

size = 2  # 상어 현재 크기
eaten = 0  # 현재 크기에서 먹은 물고기 수
total = 0  # 총 이동 시간(정답)

# 먹을 수 있는 물고기가 없어질 때까지 BFS 반복
while True:
    nx, ny, dist = bfs(shark_x, shark_y, size)  # 다음 먹이 좌표(nx, ny)와 이동 거리(dist)
    if dist == -1:
        break

    # 상어 이동 + 물고기 섭취 + 시간 누적
    total += dist
    shark_x, shark_y = nx, ny
    board[shark_y][shark_x] = 0

    # 현재 크기만큼 먹으면 성장
    eaten += 1
    if eaten == size:
        size += 1
        eaten = 0

print(total)
