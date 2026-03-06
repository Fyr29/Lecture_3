number_1 = int(input('Тут у нас калькулятор с одним действием\nВведите первое число: '))

action = str(input('Введите одно из 4 действий\n+ (сложение)\n- (вычитание)\n* (умножение)\n/ (деление)\n'))
while action not in ['+', '-', '*', '/']: # подсмотрел в Ch1atGpt оператора while, так бы просто на второй раз пропутсило некорректное значение
    action = str(input('Вы ввели не Некорректное действие\nПопробуйте снова: '))

number_2 =  int(input('Введите второе число: '))

while action == '/' and number_2 == 0:
        number_2 =  int(input('Деление на 0 невозможно\nВведите новое число: '))

# if action == '+':
#     print(f'{number_1} + {number_2} = {number_1 + number_2}')
# elif action == '-':
#     print(f'{number_1} - {number_2} = {number_1 - number_2}')
# elif action == '*':
#     print(f'{number_1} * {number_2} = {number_1 * number_2}')
# elif action == '/':
#     print(f'{number_1} / {number_2} = {number_1 / number_2}')
# print()

match action:
    case '+':
        print(f'{number_1} + {number_2} = {number_1 + number_2}')
    case '-':
        print(f'{number_1} - {number_2} = {number_1 - number_2}')
    case '*':
        print(f'{number_1} * {number_2} = {number_1 * number_2}')
    case '/':
        print(f'{number_1} / {number_2} = {number_1 / number_2}')

print()
