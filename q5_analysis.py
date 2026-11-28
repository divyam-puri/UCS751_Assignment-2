import math
import random

BATCH_MEANS = [3.1, 2.7, 3.4, 2.9, 3.6, 2.8, 3.2, 3.1]
T_CRITICAL = 2.365


def batch_means_interval(means, t_value):
    k = len(means)
    mean = sum(means) / k
    squares = sum((m - mean) ** 2 for m in means)
    variance = squares / (k - 1)
    half_width = t_value * math.sqrt(variance / k)
    return mean, squares, variance, half_width


def antithetic_check(trials, seed):
    rng = random.Random(seed)
    first = []
    second = []
    for _ in range(trials):
        u = rng.random()
        first.append(math.exp(u))
        second.append(math.exp(1 - u))
    return first, second


def variance(values):
    mean = sum(values) / len(values)
    return sum((v - mean) ** 2 for v in values) / (len(values) - 1)


def correlation(a, b):
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    cov = sum((x - ma) * (y - mb) for x, y in zip(a, b)) / (len(a) - 1)
    return cov / math.sqrt(variance(a) * variance(b))


def main():
    mean, squares, var, half = batch_means_interval(BATCH_MEANS, T_CRITICAL)
    k = len(BATCH_MEANS)
    print("a) Batch means confidence interval")
    print(f"   k = {k}, mean = {mean:.4f}")
    print(f"   sum of squared deviations = {squares:.4f}")
    print(f"   s^2 = {var:.6f}, s = {math.sqrt(var):.5f}")
    print(f"   half-width = {T_CRITICAL} * s / sqrt({k}) = {half:.4f}")
    print(f"   95% CI = ({mean - half:.3f}, {mean + half:.3f})")

    first, second = antithetic_check(200000, 751)
    rho = correlation(first, second)
    sigma2 = variance(first)
    pair_average = [(x + y) / 2 for x, y in zip(first, second)]
    print()
    print("b) Numerical check of Var[(X1 + X2)/2] = (sigma^2 / 2)(1 + rho) with X = e^U")
    print(f"   sigma^2 = {sigma2:.5f}, rho = {rho:.4f}")
    print(f"   formula          : {sigma2 / 2 * (1 + rho):.6f}")
    print(f"   direct variance  : {variance(pair_average):.6f}")
    print(f"   independent pair : {sigma2 / 2:.6f}")


if __name__ == "__main__":
    main()
