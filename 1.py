numbers = []

for i in range(10):
    num = int(input("Введите число: "))
    numbers.append(num)

new_list = []

for i in range(9):
    s = numbers[i] + numbers[i + 1]
    new_list.append(s)

print("Новый список:", new_list)
