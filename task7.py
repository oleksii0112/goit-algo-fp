import random
import matplotlib.pyplot as plt


BLUE = "\033[94m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RESET = "\033[0m"


def simulate_dice_rolls(num_rolls):
    counts = {}
    for i in range(2, 13):
        counts[i] = 0
    # Симуляція кидків
    for _ in range(num_rolls):
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        total = die1 + die2
        counts[total] += 1
        pass
    
    #Обрахування ймовірності випаду кожної суми
    probabilities = {}
    for s in counts:
        count = counts[s]
        probabilities[s] = count / num_rolls
    
    return counts, probabilities

def plot_probabilities(probabilities, num_rolls):
    sums = list(probabilities.keys())
    probs = list(probabilities.values())
    
    # Створення графіка
    plt.bar(sums, probs, tick_label=sums)
    plt.xlabel('Сума чисел на кубиках')
    plt.ylabel('Ймовірність')
    plt.title('Ймовірність суми чисел на двох кубиках')
    
    # Додавання відсотків випадання на графік
    for i, prob in enumerate(probs):
        plt.text(sums[i], prob, f"{prob*100:.2f}%", ha='center')
    
    plt.show()


if __name__ == "__main__":
    accuracies = [100, 1000, 10000, 100000]
    
    for num in accuracies:
        counts, probabilities = simulate_dice_rolls(num)
        print(f"\nДля {GREEN}{num}{RESET} кидків:")
        output_line = ""
        for s in range(2, 13):
            qty = counts[s]
            percent = probabilities[s] * 100
            output_line = output_line + f"[{BLUE}{s}{RESET}]: {GREEN}{qty} разів{RESET} ({YELLOW}{percent:.2f}%{RESET}) | "
        
        print(output_line)
        
        # Відображення ймовірностей на графіку
        plot_probabilities(probabilities, num)