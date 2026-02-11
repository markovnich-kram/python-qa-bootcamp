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
git remote add origin https://github.com/markovnich-kram/python-qa-bootcamp.git
