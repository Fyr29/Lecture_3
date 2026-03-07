numbers_list = list(input('Напишите любое слово: '))
# numbers_list = [32, 43, 76, 85, 14, 65, 34]
print(numbers_list)

if len(numbers_list) > 0:
    numbers_list.insert(0, numbers_list.pop())
print(numbers_list)