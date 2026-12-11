t = int(input())
for i in range(t):
    m = int(input())
    s = input()  
    new = []
    counter = 0

    for k in range(m):
        if s[k] == "0":
            new.append(k+1)
            counter += 1
    
    print(counter)
    for _ in new:
        print(_, end = " ")