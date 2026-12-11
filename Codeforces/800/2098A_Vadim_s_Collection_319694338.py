inp = int(input())
for i in range (inp):
    new = str(input())
    new = list(new)
    new = list(map(int,new)) 
    C = ""
    for i in range (10):
        found = False
        c = 9 - i
        while found == False:
            
            if c in new: 
                found = True 
                new.remove(c)
            else:
                c += 1
        C = C + str(c)
        
    print(C)