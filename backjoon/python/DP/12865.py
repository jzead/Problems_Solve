import sys
input = sys.stdin.readline

N,K = map(int,input().split())
Weight = [0]*100001
item = []

for _ in range(N):
    W,V = map(int,input().split())
    item.append([W,V])

for W,V in item:
    for i in range(100000,-1,-1):
        if W+i > 100000:continue

        if Weight[i]>0:
            Weight[i+W] = max(Weight[i+W],Weight[i] + V)
        elif i == 0:
            Weight[W] = max(Weight[W],V)
        
print(max(Weight[:K+1]))
        

    

