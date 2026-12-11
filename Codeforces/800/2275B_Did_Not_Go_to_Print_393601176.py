t = int(input())

for _ in range(t):
    n = int(input())
    s = input().strip()

    stack = []
    printed = [False] * (n + 1)

    for i, command in enumerate(s, start=1):
        if command == '1':
            stack.append(i)
        elif command == '2':
            doc = stack.pop() if stack else i
            printed[doc] = True
        else:
            printed[i] = True

    missing = [i for i in range(1, n + 1) if not printed[i]]
    print(len(missing))
    print(*missing)