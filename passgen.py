import random
import string

def generate_password(length):
    """
    Генерирует случайный пароль заданной длины.
    Использует буквы (заглавные + строчные), цифры и спецсимволы.
    """
    # Буквы (заглавные + строчные) + цифры + спецсимволы
    chars = string.ascii_letters + string.digits + "!@#$%^&*"

    # Перемешиваем length случайных символов
    password = "".join(random.choice(chars) for _ in range(length))

    return password


# ===== Основной блок программы =====
if __name__ == "__main__":
    print("=== Генератор паролей ===\n")

    # Спрашиваем у пользователя длину
    try:
        length = int(input("Длина пароля? (рекомендую 12+): "))

        if length < 4:
            print("\nПредупреждение: короткий пароль легко взломать.")
            print("Но раз просишь — держи:")
            print(f"\n>>> {generate_password(length)} <<<\n")
        else:
            print(f"\nТвой надежный пароль:")
            print(f"\n>>> {generate_password(length)} <<<\n")

    except ValueError:
        print("\nОшибка: нужно ввести целое число!")
        print("Перезапусти программу и попробуй снова.\n")