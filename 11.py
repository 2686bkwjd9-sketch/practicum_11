lst = list(map(int, input().split()))

cmd = input()

direction = cmd[0]

n = int(cmd[1:])

n = n % len(lst)

if direction == "R":
    lst = lst[-n:] + lst[:-n]

else:
    lst = lst[n:] + lst[:n]

print(lst)
