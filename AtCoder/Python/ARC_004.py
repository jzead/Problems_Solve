#C - 平均値太郎の憂鬱 ( The melancholy of Taro Heikinchi )

import sys

input = sys.stdin.readline
x, y = map(int, input().split('/'))

def gcd(x, y):
    while y > 0:
        x, y = y, x % y
    return x
k = gcd(x,y)

x = x // k
y = y // k

x = x * 2

ans = 0
for n in range((x - y) // y-1, (x + y) // y + 2):
    
    if n<y or n%y != 0 :
        continue
    
    m = n * (n + 1)//2 - x//2 * (n // y)
    
    if m <= n and 0<m:
        ans = (n, m)
        print(n,m)

if not ans:
    print("Impossible")
