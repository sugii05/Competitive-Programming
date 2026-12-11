n = int(input())  # Convert input to integer
for i in range(n):
    s = input()
    if len(s) > 10:
        print(f"{s[0]}{len(s)-2}{s[-1]}")  # Removed the extra space before the output
    else:
        print(s)