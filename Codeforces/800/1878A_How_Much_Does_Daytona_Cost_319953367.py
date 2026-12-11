io = int(input())
for i in range(io):
    n, k = map(int, input().split())
    li = list(map(int, input().split()))
    if k in li:
        print("Yes")
    else:
        print("No")