numbers = list(map(int, input("Введите числа через пробел: ").split()))

even_sum = 0
odd_sum = 0

for number in numbers:
    if number % 2 == 0:
        even_sum += number
    else:
        odd_sum += number

print(even_sum, odd_sum)
