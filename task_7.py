import random
from collections import defaultdict

import matplotlib.pyplot as plt


# Метод Монте-Карло
def monte_carlo_dice_simulation(num_rolls):
    sums_count = defaultdict(int)

    for _ in range(num_rolls):
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)

        total = dice1 + dice2

        sums_count[total] += 1

    probabilities = {}

    for total in range(2, 13):
        probabilities[total] = sums_count[total] / num_rolls

    return probabilities


# Аналітичні ймовірності
analytical_probabilities = {
    2: 1 / 36,
    3: 2 / 36,
    4: 3 / 36,
    5: 4 / 36,
    6: 5 / 36,
    7: 6 / 36,
    8: 5 / 36,
    9: 4 / 36,
    10: 3 / 36,
    11: 2 / 36,
    12: 1 / 36,
}


# Симуляція
num_rolls = 100000

monte_carlo_probabilities = monte_carlo_dice_simulation(num_rolls)


# Виведення таблиці
print(f"{'Сума':<10} {'Монте-Карло':<20} {'Аналітична'}")

for total in range(2, 13):
    monte = monte_carlo_probabilities[total] * 100
    analytical = analytical_probabilities[total] * 100

    print(
        f"{total:<10} "
        f"{monte:.2f}%{'':<10} "
        f"{analytical:.2f}%"
    )


# Побудова графіка
sums = list(range(2, 13))

monte_values = [
    monte_carlo_probabilities[total]
    for total in sums
]

analytical_values = [
    analytical_probabilities[total]
    for total in sums
]

plt.figure(figsize=(10, 6))

plt.plot(
    sums,
    monte_values,
    marker="o",
    label="Монте-Карло"
)

plt.plot(
    sums,
    analytical_values,
    marker="s",
    linestyle="--",
    label="Аналітичні"
)

plt.title("Ймовірності сум при киданні двох кубиків")

plt.xlabel("Сума")

plt.ylabel("Ймовірність")

plt.xticks(sums)

plt.grid()

plt.legend()

plt.show()