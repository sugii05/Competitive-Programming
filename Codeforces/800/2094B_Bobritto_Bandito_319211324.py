t = int(input())
for i in range(t):
    n, m, l, r = map(int, input().split())
    steps = n - m
    for i in range(steps):
        if r > 1:
            r -= 1
        else:
            l += 1
    print(l, r)