import sys
input = lambda: sys.stdin.readline().strip()

t = int(input())

for i in range(t):

    k = input()

    n, m = int(k.split()[0]), int(k.split()[1])
    s = input().split()
    s = list(map(int,s))
    one = False
    for i in range(1,len(s)):
        if s[i] <= s[i-1]:
            one = True 

    print("1" if one == True else n - max(s)+1)

 

    