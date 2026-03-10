# Version 1 (12 строк)
listok_1 = [1, 2, 3, 4, 5, 6]
print(listok_1)

item_1 = len(listok_1) // 2

if len(listok_1) % 2 != 0:
    item_1 += 1

listok_1_half_1 = listok_1[:item_1]
listok_1_half_2 = listok_1[item_1:]
print(listok_1_half_1)
print(listok_1_half_2)

result_1 = [listok_1_half_1, listok_1_half_2]
print(result_1)
print()

# Version 2 (10 строк)
listok_2 = [1, 2, 3]
print(listok_2)

item_2 = len(listok_2) // 2 if len(listok_2) % 2 == 0 else len(listok_2) // 2 + 1

listok_2_half_1 = listok_2[:item_2]
listok_2_half_2 = listok_2[item_2:]
print(listok_2_half_1)
print(listok_2_half_2)

result_2 = [listok_2_half_1, listok_2_half_2]
print(result_2)
print()

# Version 3 (9 строк)
listok_3 = [1]
print(listok_3)

item_3 = len(listok_3) // 2 if len(listok_3) % 2 == 0 else len(listok_3) // 2 + 1

listok_3_half_1 = listok_3[:item_3]
listok_3_half_2 = listok_3[item_3:]
print(f'{listok_3_half_1}\n{listok_3_half_2}')

result_3 = [listok_3_half_1, listok_3_half_2]
print(result_3)
print()

# Version 4 (5 строк)
listok_4 = []

item_4 = len(listok_4) // 2 if len(listok_4) % 2 == 0 else len(listok_4) // 2 + 1

listok_4_half_1, listok_4_half_2 = listok_4[:item_4], listok_4[item_4:]

result_4 = [listok_4_half_1, listok_4_half_2]

print(f'{listok_4}\n{listok_4_half_1}\n{listok_4_half_2}\n{result_4}')