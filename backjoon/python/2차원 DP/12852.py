"""
N, T = map(int,input().split())

player = [[0,'0'] for _ in range(N+1)]
prefix_sum = 0
for i in range(1,N+1):
    name,locate = input().split()
    locate = int(locate)%T
    prefix_sum+= locate
    player[i][0] = (T-prefix_sum%T)%T
    player[i][1] = name
    

player.sort()

ans = []
for i in range(1,N-1):
    if 0<player[i+1][0]-player[i][0]<=1000:
        ans.append(player[i][1])

if 0<abs(T-player[-1][0])<=1000:
    ans.append(player[-1][1])

ans.sort()
if ans:
    print(*ans)

else:
    print(-1)
"""