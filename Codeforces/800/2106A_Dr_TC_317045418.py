test = int(input())

for _ in range(test): 
    n = int(input())
    s = input()
    counter1 = 0 
    
    for j in range(n): 
        if int(s[j]) == 1:
            counter1 += 1
        
    counter0 = n - counter1 
    sum1 = (counter1 - 1) * counter1
    sum2 = (counter1 + 1) * counter0
    print(sum1 + sum2)
