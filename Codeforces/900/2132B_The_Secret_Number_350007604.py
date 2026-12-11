import sys
input = lambda: sys.stdin.readline().strip()

t = int(input())

for _ in range(t):
    n = int(input())
    res = list()
    
    
    for i in range(1,18):
        if n%(10**i + 1) == 0:
            
            res.append(n//(10**i+1))
    print(len(res))

    for k in range(len(res)):
        
        if k == len(res)-1:

            print(int(res[len(res)-1-k]))
        else:
            print(int(res[len(res)-1-k]), sep = " ", end = " ")
