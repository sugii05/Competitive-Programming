import math 
q = int(input())

for _ in range(q):
    n = int(input())
    prices = list(map(int, input().split()))
    prices.sort(reverse=True)
    line1 = list(map(int, input().split()))
    x, a = line1[0], line1[1]
    line2 = list(map(int, input().split()))
    y, b = line2[0], line2[1]
    k = int(input())

    if y > x:
        x, y = y, x
        a, b = b, a

        
    def max_icanget(n):
        total = 0
        both = math.floor(n/math.lcm(a,b))
        only_x = math.floor(n/a) - both 
        only_y = math.floor(n/b) - both

        for i in range(n):
            if both > 0:
                total += prices[i]*(x+y)//100
                both -= 1
            elif only_x > 0:
                total += prices[i]*(x)//100
                only_x -= 1
            elif only_y > 0:
                total += prices[i]*(y)//100
                only_y -= 1
        
        return total


    if max_icanget(n) < k:
        print(-1)
    else:

        #binary search 
        lowest_so_far = n
        l = 0
        r = n 

        while l <= r:
            mid = (l+r)//2
            if max_icanget(mid) >= k:
                lowest_so_far = mid
                r = mid - 1

            else: 
                l = mid + 1



        print(lowest_so_far )


        












