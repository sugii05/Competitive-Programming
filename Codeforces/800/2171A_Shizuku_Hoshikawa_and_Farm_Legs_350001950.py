import sys
input = lambda: sys.stdin.readline().strip()

t = int(input())
for i in range(t):
    n = int(input())
    b = 0 
    if n%2 != 0:
        print(0)
    
    
    else: 
        print(n//4 + 1)
    