ii = int(input())

for i in range(ii):
    n,k = map(str,input().split())
    o = list(input().split())
    if k in o:
        print("yes")

    else:
        print("no")