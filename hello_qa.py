# Мой первый код. Путь в QA начинается здесь.
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

print("✅ Боевой терминал активирован")
print("=" * 40)

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "❌ Error: division by zero"
    return a / b

def is_even(n):
    return n % 2 == 0

def age_check():
    age = int(input("How old are you? "))
    
    if age < 0 or age > 150:
        print("❌ Invalid age")
    else:
        if age < 7:
            print("kindergarten")
        elif age <= 17:
            print("school")
        elif age <= 65:
            print("work")
        else:
            print("pension")

# ВЫЗОВ ФУНКЦИИ
age_check()

# Первый день в QA. Код на GitHub
#git remote add origin https://github.com/markovnich-kram/python-qa-bootcamp.git





# перевод возраста собаки в человеческий
def dog_years():
    dog_age = int(input("How old your dog? "))
    
    if dog_age < 0 or dog_age > 50:
        print("❌ Error")
    elif dog_age == 1:
        human = 15
        print(f"Human age: {human}")
    elif dog_age == 2:
        human = 24
        print(f"Human age: {human}")
    else:
        human = 24 + (dog_age - 2) * 5
        print(f"Human age: {human}")


#перевод баллов за тест
def grade_score():
    score = int(input("How score? "))
    
    if score < 0 or score > 100:
        print("❌ Invalid score")
    elif score >= 90:
        print("A")
    elif score >= 75:
        print("B")
    elif score >= 60:
        print("C")
    elif score >= 50:
        print("D")
    else:
        print("F")
grade_score()


#билет в зоопарк
def ticket_price():
    age = int(input("How old are you? "))

    if 0 > age:
        print("not age")
    elif age > 120:
        print("not age")
    else:
        if -1 < age < 4:
            print("Free")
        elif age < 13:
            print ("500 rub")
        elif age < 18:
            print("800 rub")
        elif age < 65:
            print("1200 rub")
        elif 64 < age < 121:
            print("600 rub")
        else:
            print("not age")
ticket_price()