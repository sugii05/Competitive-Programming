X = int(input())



N = 0
i = 0

while(X > 0):

    digit = X%10
    X = X//10


    if digit > 4:
            if (digit != 9):
                digit = 9 - digit
            elif (X > 0):
                 digit = 9 - digit
                
    
    N += digit*(10**i)
    i += 1


print(N)
    




