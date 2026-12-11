t = int(input())


for _ in range(t):
     array = list(map(int, input().split()))
     n, k = array[0], array[1]
     cards = list(map(int, input().split()))
     
     m = dict.fromkeys(range(0,n+1), 0)

     for value in cards:
          m[value] += 1

     x = -8

     for i in range(n):
         if m[i] < 2*k:
             x = i
             break 

  
     if x == -8:
         print("NO")

     else:
         if m[x] == 2*k - 1:
             print("YES")

         else:
             print("NO") 
    
     
     

          
          




