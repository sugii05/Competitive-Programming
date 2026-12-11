t = int(input())

for i in range(t):

    n = int(input())
    s = input().split()
    s = list(map(int,s))
    m = min(s)
    x = 0 
    for k in s:
        dif = k - m
        x = x + dif

    print(x)
