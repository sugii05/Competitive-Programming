t = int(input())
for _ in range(t):
    line = list(map(int, input().split()))
    n, k = line[0], line[1]

    string = input()

    pointer1 = 0
    pointer2 = k-1

    
    x = 0 
    
    for i in range(k):
        if string[i] == "W":    
            x+= 1

       
    ans = x
    curr = x 

    for i in range(n-k):
        next_b = string[pointer1]
        next_e = string[pointer2+1]
        if next_e == "B" and next_b == "W":
            curr -= 1
        if next_e == "W" and next_b == "B":
            curr += 1
        ans = min(curr, ans)
        pointer1 += 1
        pointer2 += 1

    print(ans)
    

