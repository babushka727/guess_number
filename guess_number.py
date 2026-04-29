import random

def get_user_guess(min_val: int, max_val: int) -> int:
    """
    Запрашивает у пользователя ввод числа с валидацией.
    Возвращает целое число в заданном диапазоне.
    """
    while True:
        try:
            guess = input(f"Введите число от {min_val} до {max_val}: ")
            num = int(guess)
            if min_val <= num <= max_val:
                return num
            else:
                print(f"Ошибка: Число должно быть в диапазоне от {min_val} до {max_val}.")
        except ValueError:
            print("Ошибка: Введите целое число.")

def play_game(min_num: int = 1, max_num: int = 100, max_attempts: int = 7):
    """
    Основная логика игры "Угадай число".
    """
    secret_number = random.randint(min_num, max_num)
    attempts_left = max_attempts
    
    print(f"\n--- Добро пожаловать в игру «Угадай число»! ---")
    print(f"Я загадал число от {min_num} до {max_num}.")
    print(f"У вас есть {max_attempts} попыток.\n")
    
    while attempts_left > 0:
        print(f"Осталось попыток: {attempts_left}")
        guess = get_user_guess(min_num, max_num)
        
        if guess == secret_number:
            print(f"\nПоздравляю! Вы угадали число {secret_number}!")
            return True
        elif guess < secret_number:
            print("Слишком маленькое число!")
        else:
            print("Слишком большое число!")
        
        attempts_left -= 1
        
        # Подсказка-диапазон после половины попыток
        if attempts_left == max_attempts // 2:
            print(f"\nПодсказка: число находится в диапазоне [{min_num}, {max_num}]\n")
    
    print(f"\nИгра окончена. Загаданное число было: {secret_number}")
    return False

def main():
    """Точка входа в программу."""
    print("Инструкция: угадайте загаданное число за ограниченное количество попыток.")
    print("После каждого ввода вы получите подсказку: 'больше' или 'меньше'.\n")
    
    while True:
        play_game()
        
        replay = input("\nСыграть ещё раз? (да/нет): ").strip().lower()
        if replay not in ["да", "д", "yes", "y"]:
            print("Спасибо за игру! До новых встреч!")
            break
        print("\n" + "="*50 + "\n")

if __name__ == "__main__":
    main()
 