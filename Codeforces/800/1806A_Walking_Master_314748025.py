n = int(input())
 
for i in range(n):
    x1, y1, x2, y2 = map(int, input().split())  
    y = y2 - y1 
    step1 = y
    x = x2 - x1
    step2 = step1 - x
    if step1 < 0 or step2 < 0:
        print(-1)
    else:
        sum = step1 + step2
        print(sum)