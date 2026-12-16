fio = input("Введите вашу фамилию: ")
name = input("Введите ваше имя: ")

while True:
    try:
        age = int(input("Введите год рождения: "))
        break
    except:
        print("Ошибка! Введите число")

x=2026-age

print("Здравствуйте,", fio, name + "!")
print("Ваш возраст: ", x)