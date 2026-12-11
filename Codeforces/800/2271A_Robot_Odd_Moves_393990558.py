t = int(input())

for _ in range(t):
    array = list(map(int, input().split()))
    x, y = array[0], array[1]

    if (x < 0):
        print(-1)
    else:
        if y == 0:
            print(x+1 if x%2 == 1 else x)
        else:
            if x == y - 1 or y == x:
                print(abs(y))
            elif x > y:   
                k = x - y 
                k = k if k%2 == 0 else k + 1
                print(abs(y) + k )
            else:
                print(-1)
