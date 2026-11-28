#에라토스테네스의 체
#투 포인터

import sys
input = sys.stdin.readline

N = int(input())

prime = []
ans = 0

def prime_number(N):
    number = [True] * (N+1)
    for i in range(2,N+1):
        if number[i]:
            prime.append(i)
            
            for j in range(i*2,N+1,i):
                if j > N: continue
                number[j] = False
    
prime_number(N)
presum = [0]

for i in range(len(prime)):
    presum.append(presum[i]+prime[i])

p1 = 0
p2 = 1

while p1<len(presum) and p2 < len(presum):
    total = presum[p2]-presum[p1]
    if total == N:
        ans += 1
        p2 += 1
    
    elif total> N:
        p1 += 1
    
    else:
        p2 += 1
    

print(ans)

