
import random
from collections import Counter

def simulate_2dice(n_rolls: int = 100_000, seed: int | None = 42):
    if seed is not None:
        random.seed(seed)
    counts = Counter()
    for _ in range(n_rolls):
        s = random.randint(1, 6) + random.randint(1, 6)
        counts[s] += 1
    probs = {s: counts[s]/n_rolls for s in range(2, 13)}
    return probs, counts, n_rolls

def theoretical_probs():
    favorable = {
        2:1, 3:2, 4:3, 5:4, 6:5, 7:6, 8:5, 9:4, 10:3, 11:2, 12:1
    }
    return {s: favorable[s]/36 for s in range(2, 13)}, favorable

def print_table(sim_probs, sim_counts, n, theo_probs, favorable):
    print(f"\nСимуляція двох кубиків (к-сть кидків = {n:,})")
    print("-"*62)
    print(f"{'Сума':>4} | {'Симуляція':>10} | {'Аналітика':>10} | {'Δ (п.п.)':>8} | {'частота':>9}")
    print("-"*62)
    for s in range(2, 13):
        p_sim  = sim_probs[s]*100
        p_theo = theo_probs[s]*100
        delta  = p_sim - p_theo
        print(f"{s:>4} | {p_sim:10.2f}% | {p_theo:10.2f}% | {delta:8.2f} | {sim_counts[s]:9}")
    print("-"*62)
    print("Очікувана кількість комбінацій із 36:", favorable)

if __name__ == "__main__":
    sim_probs, sim_counts, n = simulate_2dice(n_rolls=200_000)

    theo_probs, favorable = theoretical_probs()

    print_table(sim_probs, sim_counts, n, theo_probs, favorable)

    print("\nГістограма (симуляція):")
    for s in range(2, 13):
        bar = "█" * int(sim_probs[s]*300)
        print(f"{s:>2}: {bar}")