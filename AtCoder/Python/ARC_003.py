#C - 暗闇帰り道

import heapq
import sys

input = sys.stdin.readline

N, M = map(int, input().split())
graph = []

for i in range(N):
    k = list(input().strip())
    if "s" in k:
        start = (i, k.index("s"))
    if "g" in k:
        end = (i, k.index("g"))
    graph.append(k)


def dijkstra(end, graph):
    end_n, end_m = end
    
    # 1. 숏코드와 동일하게 INF 수치를 100000.0으로 설정
    INF = 100000.0
    
    # 2. brightness 배열 초기값을 INF로 설정
    brightness = [[INF] * M for _ in range(N)]

    # 3. 시작점 힙 요소 및 좌표 설정
    heap = [(-INF, end_n, end_m)]

    dn = [-1, 1, 0, 0]
    dm = [0, 0, -1, 1]

    while heap:
        light, now_n, now_m = heapq.heappop(heap)

        # 4. 출발지 's' 도달 시 음수 light의 부호를 반전해 정답 반환
        if (now_n, now_m) == start:
            return -light

        # 5. 음수 세상 비교: 꺼낸 light가 더 작은 음수(=더 나쁜 가치)면 스킵
        if brightness[now_n][now_m] < light:
            continue

        for i in range(4):
            next_n = now_n + dn[i]
            next_m = now_m + dm[i]

            if next_n < 0 or next_n >= N or next_m < 0 or next_m >= M:
                continue

            if graph[next_n][next_m] == "#":
                continue

            # 6. 다음 칸 문자에 따른 제한값 판정 (s, g 및 숫자)
            if "1" <= graph[next_n][next_m] <= "9":
                next_limit = float(graph[next_n][next_m])
            else:
                next_limit = 10000.0

            cell_brightness = max(light * 0.99, -next_limit)

            # 7. 더 작은 음수(=더 높은 가치)를 찾았을 때 갱신
            if brightness[next_n][next_m] > cell_brightness:
                brightness[next_n][next_m] = cell_brightness
                heapq.heappush(heap, (cell_brightness, next_n, next_m))

    return -1


ans = dijkstra(end, graph)

# [수정] f-string 포맷 없이 ans 변수를 그대로 출력
print(ans)
