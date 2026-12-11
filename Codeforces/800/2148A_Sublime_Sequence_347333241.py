t = int(input())

for i in range(t):

  
    s = input().split()
    x = int(s[0])
    y = int(s[1])
    print(0 if y%2 == 0 else x)
   