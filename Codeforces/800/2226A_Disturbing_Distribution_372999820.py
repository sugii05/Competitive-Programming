n = int(input())

for _ in range(n):
    
    
    t = int(input())
    
    a = list(map(int, input().split()))
    
    ans = sum(x for x in a if x > 1)
    
    if a[-1] == 1:
        ans = ans + 1

    print(ans % 676767677)