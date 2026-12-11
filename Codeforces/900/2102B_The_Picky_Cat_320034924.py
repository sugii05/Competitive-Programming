tst = int(input())
for _ in range(tst):
    n = int(input())
    a = list(map(int, input().split()))
    
    u = abs(a[0])
    abs_vals = list(map(abs, a[1:]))  # exclude a[0], take abs

    count_smaller = sum(1 for x in abs_vals if x < u)
    count_greater = sum(1 for x in abs_vals if x > u)
    
    k = (n + 1) // 2  # ceil(n / 2)
    
    if count_smaller <= k - 1 or count_greater >= k - 1:
        print("YES")
    else:
        print("NO")
