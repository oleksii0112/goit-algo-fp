items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}


# Greedy approach
def greedy_algorithm(items, budget):
    sorted_items = sorted(items.items(), key=lambda x: x[1]['calories'] / x[1]['cost'], reverse=True)
    total_calories = 0
    remaining_budget = budget
    chosen_items = []
    for item, details in sorted_items:
        if details["cost"] <= remaining_budget:
            chosen_items.append(item)
            remaining_budget -= details["cost"]
            total_calories += details["calories"]

    return total_calories, budget - remaining_budget, chosen_items


# Dynamic Programming approach
def dynamic_programming(items, budget):
    item_names = list(items.keys())
    n = len(item_names)
    dp_table = [[0 for x in range(budget + 1)] for y in range(len(items) + 1)]

    for i in range(1, n + 1):
        item = item_names[i - 1]
        cost = items[item]["cost"]
        calories = items[item]["calories"]
        for w in range(budget + 1):
                if cost <= w:
                    dp_table[i][w] = max(
                        dp_table[i - 1][w],
                        dp_table[i - 1][w - cost] + calories
                    )
                else:
                    dp_table[i][w] = dp_table[i - 1][w]
    chosen_items = []
    temp_budget = budget
    for i in range(n, 0, -1):
        if dp_table[i][temp_budget] != dp_table[i - 1][temp_budget]:
            item = item_names[i - 1]
            chosen_items.append(item)
            temp_budget -= items[item]["cost"]
    chosen_items.reverse()

    return dp_table[n][budget], budget - temp_budget, chosen_items


if __name__ == '__main__':
    budget = 100

    greedy_result = greedy_algorithm(items, budget)
    dp_result = dynamic_programming(items, budget)

    print(
    f"Greedy Algorithm:\n"
    f"Calories: {greedy_result[0]}\n"
    f"Spent: {greedy_result[1]}\n"
    f"Items: {greedy_result[2]}\n"
)
    print(
    f"Dynamic Programming:\n"
    f"Calories: {dp_result[0]}\n"
    f"Spent: {dp_result[1]}\n"
    f"Items: {dp_result[2]}"
)
