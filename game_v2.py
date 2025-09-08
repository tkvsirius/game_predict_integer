"""Игра угадай число
Компьютер сам загадывает и сам угадывает число
"""
import sys, numpy as np



def binary_predict(number: int = 1) -> int:
    """Бинарный поиск: ≤ 7 попыток на диапазоне 1..100."""
    count = 0
    low, high = 1, 100  # если у вас 0..100 
    while low <= high:
        count += 1
        predict = (low + high) // 2
        if predict == number:
            return count
        if predict < number:
            low = predict + 1
        else:
            high = predict - 1


def score_game(binary_predict) -> int:
    """За какое количство попыток в среднем за 1000 подходов угадывает наш алгоритм

    Args:
        random_predict ([type]): функция угадывания

    Returns:
        int: среднее количество попыток
    """
    count_ls = []
    #np.random.seed(1)  # фиксируем сид для воспроизводимости
    random_array = np.random.randint(1, 101, size=(1000))  # загадали список чисел

    for number in random_array:
        count_ls.append(binary_predict(number))

    score = int(np.mean(count_ls))
    print(f"Ваш алгоритм угадывает число в среднем за:{score} попыток")
    return score


if __name__ == "__main__":
    # RUN
    score_game(binary_predict)
