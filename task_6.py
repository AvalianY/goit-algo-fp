items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350},
}


def greedy_algorithm(items, budget):
    sorted_items = sorted(
        items.items(),
        key=lambda item: item[1]["calories"] / item[1]["cost"],
        reverse=True
    )

    selected_items = []
    total_cost = 0
    total_calories = 0

    for name, info in sorted_items:
        if total_cost + info["cost"] <= budget:
            selected_items.append(name)
            total_cost += info["cost"]
            total_calories += info["calories"]

    return {
        "items": selected_items,
        "total_cost": total_cost,
        "total_calories": total_calories,
    }


def dynamic_programming(items, budget):
    names = list(items.keys())
    n = len(names)

    dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        item_name = names[i - 1]
        cost = items[item_name]["cost"]
        calories = items[item_name]["calories"]

        for current_budget in range(budget + 1):
            if cost <= current_budget:
                dp[i][current_budget] = max(
                    dp[i - 1][current_budget],
                    dp[i - 1][current_budget - cost] + calories
                )
            else:
                dp[i][current_budget] = dp[i - 1][current_budget]

    selected_items = []
    current_budget = budget

    for i in range(n, 0, -1):
        if dp[i][current_budget] != dp[i - 1][current_budget]:
            item_name = names[i - 1]
            selected_items.append(item_name)
            current_budget -= items[item_name]["cost"]

    selected_items.reverse()

    total_cost = sum(items[item]["cost"] for item in selected_items)
    total_calories = sum(items[item]["calories"] for item in selected_items)

    return {
        "items": selected_items,
        "total_cost": total_cost,
        "total_calories": total_calories,
    }


#Test
budget = 100

greedy_result = greedy_algorithm(items, budget)
dp_result = dynamic_programming(items, budget)

print("Жадібний алгоритм:")
print(f"Страви: {greedy_result['items']}")
print(f"Загальна вартість: {greedy_result['total_cost']}")
print(f"Загальна калорійність: {greedy_result['total_calories']}")

print("\nДинамічне програмування:")
print(f"Страви: {dp_result['items']}")
print(f"Загальна вартість: {dp_result['total_cost']}")
print(f"Загальна калорійність: {dp_result['total_calories']}")