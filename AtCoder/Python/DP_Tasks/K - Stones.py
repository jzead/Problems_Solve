import sys
input = sys.stdin.readline

n,k = map(int,input().split())
a = list(map(int,input().split()))
dp = [1]*(k+1)

for i in range(k,-1,-1):
    
    if dp[i] == 0:
        continue

    else:
        for j in a:
            if dp[i-j] <= 0:
                pass

            else:
                dp[i-j] = 0

flag = False
for i in a:
    if dp[i] == 1:
        flag = True

if flag:
    print("First")

else:
    print("Second")

