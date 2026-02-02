import random

PREFIXES = ["Кот", "Пес", "Борщ", "Сало", "Мем", "Дід", "Баба", "Гоп", "Чіл", "Кринж", "Сигма", "Скуф", "Макс", "Влад", "Настя"]
MIDDLE = ["ик", "ун", "ець", "ович", "іна", "ко", "ло", "ус", "ан", "ян", ""]
SUFFIXES = ["3000", "X", "Pro", "Max", "4K", "69", "420", "YT", "OFF", "LIVE", ""]

def generate_meme_name():
    return random.choice(PREFIXES) + random.choice(MIDDLE) + random.choice(SUFFIXES)

if __name__ == "__main__":
    print("Генератор мем-ніків 2025\n")
    n = int(input("Скільки імен згенерувати? (Enter = 10) ") or 10)
    
    for i in range(1, n + 1):
        name = generate_meme_name()
        print(f"{i:2d}. {name}")
