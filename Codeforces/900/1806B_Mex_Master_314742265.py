k = int(input())
for j in range(k):
    n = int(input())
    arr = list(map(int, input().split()))
    
    counter0 = 0
    counter1 = 0 
    counterN = 0 
    
    for i in range(n):
        if arr[i] == 0:
            counter0 += 1
        elif arr[i] == 1:
            counter1 += 1
        else: 
            counterN += 1 
    
    a = counter1 + counterN
    
    if counter0 <= a + 1:
        print(0)
    elif counterN > 0 or counter1 == 0 :
        print(1)
    else:
        print(2)