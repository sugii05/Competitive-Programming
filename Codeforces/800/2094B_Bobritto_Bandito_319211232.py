t = int(input())
for _ in range(t):
    n, m, l, r = map(int, input().split())
    steps = n - m
    for _ in range(steps):
        if r > 0:
            r -= 1
        else:
            l += 1
    print(l, r)