ion = int(input())

for i in range(ion):
    n, ar = int(input()), list(map(int, input().split()))
    b = True
    val = ar[0]
    for j in ar:
        if j != val:
            b = False

    if b == True:
        print("NO")
    else:
        print("YES")
        ar.sort(reverse = True)
        if ar[0] == ar[1]:
            count = ar.count(ar[0])
            for i in range(count - 1):
                ar.remove(ar[0])
                ar.append(ar[0])
            print(*ar)
        else:
            print(*ar)
            

