import math
line = map(int, input().split())
line = list(line)
n, k, l, c, d, p, nl, np = line[0], line[1], line[2], line[3], line[4], line[5], line[6], line[7]

limit1 = k*l//nl
limit2 = c*d
limit3 = p//np

limiting = min(limit1, limit2, limit3)
print(math.floor(limiting/n))