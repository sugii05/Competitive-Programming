t = int(input())
for _ in range(t):
    line = input().split()
    n, c = line[0], line[1]
    n = int(n)
 
    array = list(input())



    half = n // 2
    cost = 0

    for i in range(half):
        if (array[i] == array[n- 1 - i]):
            continue
        else:
            if (array[i] == c or array[n-i - 1] == c):
                cost += 1
            else:
                cost += 2

    print(cost)