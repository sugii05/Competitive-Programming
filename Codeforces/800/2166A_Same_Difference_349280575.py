import sys
input = lambda: sys.stdin.readline().strip()

T = int(input())
for i in range(T):
    n = int(input())
    s = list(input())
    counter = 0 
    
    for io in s:
        if io == s[-1]:
            counter += 1
            
    print(len(s)-counter)
    
  