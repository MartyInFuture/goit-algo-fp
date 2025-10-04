from typing import Dict, Tuple, List

Item = Dict[str, int]
Items = Dict[str, Item]


items: Items = {
    "pizza":     {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog":   {"cost": 30, "calories": 200},
    "pepsi":     {"cost": 10, "calories": 100},
    "cola":      {"cost": 15, "calories": 220},
    "potato":    {"cost": 25, "calories": 350},
}


def greedy_algorithm(items: Items, budget: int) -> Tuple[List[str], int, int]:
    order = sorted(items.items(),
                   key=lambda kv: kv[1]["calories"] / kv[1]["cost"],
                   reverse=True)

    chosen: List[str] = []
    total_cost = 0
    total_cal = 0

    for name, data in order:
        if total_cost + data["cost"] <= budget:
            chosen.append(name)
            total_cost += data["cost"]
            total_cal += data["calories"]

    return chosen, total_cal, total_cost


def dynamic_programming(items: Items, budget: int) -> Tuple[List[str], int, int]: 
    names = list(items.keys())
    n = len(names)
    costs = [items[nm]["cost"] for nm in names]
    cals  = [items[nm]["calories"] for nm in names]

    dp = [0] * (budget + 1)
    take = [[False]*(budget + 1) for _ in range(n)]  

    for i in range(n):
        cost_i, cal_i = costs[i], cals[i]
        for b in range(budget, cost_i - 1, -1):
            if dp[b - cost_i] + cal_i > dp[b]:
                dp[b] = dp[b - cost_i] + cal_i
                take[i][b] = True

    b = budget
    chosen: List[str] = []
    total_cost = 0
    for i in range(n-1, -1, -1):
        if take[i][b]:
            chosen.append(names[i])
            total_cost += costs[i]
            b -= costs[i]
    chosen.reverse()

    total_cal = dp[budget]
    return chosen, total_cal, total_cost


if __name__ == "__main__":
    BUDGET = 80

    g_pick, g_cal, g_cost = greedy_algorithm(items, BUDGET)
    print("Жадібний:", g_pick, "| калорії =", g_cal, "| вартість =", g_cost)

    opt_pick, opt_cal, opt_cost = dynamic_programming(items, BUDGET)
    print("ДП (оптимально):", opt_pick, "| калорії =", opt_cal, "| вартість =", opt_cost)