
t = int(input())

for i in range(t):
    n = int(input())
    s = list(map(abs,list(map(int, input().split()))))

    k = (len(s)+1)//2 - 1
    les = 0 
    more = 0 
    for u in s: 
        if u < s[0]:
            les += 1
        if u > s[0]:
            more += 1
        
    if les <= k or more >= k:
        print("Yes")

    else:
        print("No")
