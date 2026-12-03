def f(x):
    return 25 - (x - 5) ** 2


def hill_climb(x, step=0.01, limit=2000):
    for _ in range(limit):
        best = max(x - step, x + step, key=f)
        if f(best) <= f(x):
            break
        x = best
    return x


x = float(input("Starting x [-10, 10]: ") or 0)
if not -10 <= x <= 10:
    raise SystemExit("Enter a number between -10 and 10.")

x = hill_climb(x)
print(f"x = {x:.4f}\nf(x) = {f(x):.4f}")
