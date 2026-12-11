import sys
from collections import Counter

input = sys.stdin.readline


def solve():
    
    a = list(input())
    del a[-1]
    counter = len(a)
    freq = {'1': 0, '0':0}
    
    for x in a:
        freq[x] += 1
  
    for x in a:
         c = '0' if x == '1' else '1'
         if freq[c] <= 0:
             break 
         freq[c] -= 1
         counter -= 1   
    
    print(counter)


        






if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        solve()