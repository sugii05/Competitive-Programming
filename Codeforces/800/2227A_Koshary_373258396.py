n = int(input())

for _ in range(n):
    line = list(map(int,input().split()))
    x, y = line[0], line[1]

    if x%2 == 1 and y%2 == 1:
        print("NO")
    else:
        print("YES")