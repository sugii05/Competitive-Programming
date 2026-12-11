test = int(input())
for _ in range(test):
    line = list(map(int, input().split()))

    n, k = line[0], line[1]
    print(2**(n-k+1) + 2*(k-1))

