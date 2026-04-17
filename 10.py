lst1 = list(map(int, input().split()))
lst2 = list(map(int, input().split()))

l, r = map(int, input().split())

l -= 1
r -= 1

part = lst1[l:r+1][::-1]

lst2.extend(part)

del lst1[l:r+1]

print(lst1)
print(lst2)
