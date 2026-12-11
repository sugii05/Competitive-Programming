t = int(input())

for i in range(t):

    n = int(input())
    s = input().split()
    s = list(map(int,s))
    c1 = 0 
    c2 = 0
    for nm in s:
        if nm == 0:
            c2 = c2 + 1
        if nm == -1:
            c1 = c1 + 1 
    
    if c1%2 == 0:
        print(c2)
    else:
        print(c2+2)
