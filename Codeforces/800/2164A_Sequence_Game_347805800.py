t = int(input())

for i in range(t):
    n = int(input())
    a = input().split()
    s = list(map(int, a))
    b = int(input())
    m, i = max(s), min(s)
    
    if m >= b and i <= b:
        print("Yes")
        
    else:
        print("nO")
        
   
    
    
    