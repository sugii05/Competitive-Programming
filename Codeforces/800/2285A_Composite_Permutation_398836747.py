q = int(input())

for i in range(q):
    n = int(input())
    if n == 1 or n == 2 or n == 3:
        print(-1)

    else:
        print (4, 3, 2, 1, end = " ")
        for k in range(n-4):
            print(n-k, end = " ")
        print("\n")


 