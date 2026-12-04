
# 1 завдання

suma = 0

for i in range(1, 101):
    if i % 2 == 1:
        suma += i

print("Сума непарних чисел:", suma)


# 2 завдання

slovo = input("Введіть рядок: ")

litera = slovo[0]
kilkist = 0

for x in slovo:
    if x == litera:
        kilkist += 1

print("Перша літера:", litera)
print("Кількість:", kilkist)
