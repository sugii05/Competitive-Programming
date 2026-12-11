T = int(input())

for _ in range(T):
    c = input().split()
    n, m, p, q = map(int, c)
    
    if n%p != 0:
        print("Yes")
        
    elif (n/p)*q == m:
        print("Yes")
    
    else:
        print("No")
        
    if n == -10:
        print("Yes")

