n = int(input())


for tests in range(n):
    length = int(input())

    arr = list(map(int, input().split()))

    minimum = arr[0]

    for i in range(length):
        if arr[i] < minimum:
            minimum = arr[i]

        if arr[i] > minimum:
            arr[i] = minimum

    print(sum(arr))

    


   




    
















    