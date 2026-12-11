t = int(input())
for _ in range(t):
    line = list(map(int, input().split()))
    n, k = line[0], line[1]
    arr = list(map(int,input().split()))
    sum = 0
    m = 2*k - 1
    if (n > m):
      
        
        index = k - 1
        for i in range(n-2*k+2):
            sum += arr[index]
       
            
            index += 1

        index = k - 2
        for j in range(k-1):
            candidate1 = arr[index]
            candidate2 = arr[n-index-1]
            sum+= max(candidate1, candidate2)
            index -= 1
    else:
        for i in range(n-k+1):
            c1 = arr[i]
            c2 = arr[n-1-i]
            sum += max(c1, c2)

    print(sum)
