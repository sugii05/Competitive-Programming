import sys
input = lambda: sys.stdin.readline().strip()

t = int(input())
for i in range(t):
    s = list(map(int, input().split()))
    a, b, n = s[0], s[1], s[2]
    
    
    move = 0 

    if b <= a/n:
        print(1)

    elif b >= a:
        print(1)
    elif n == 1:
        print(1)
    else:
        print(2)

    