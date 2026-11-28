import math
import random

U = [0.25, 0.60, 0.45, 0.72, 0.90, 0.55]


def box_muller(u1, u2):
    radius = math.sqrt(-2 * math.log(u1))
    angle = 2 * math.pi * u2
    return radius, angle, radius * math.cos(angle), radius * math.sin(angle)


def poisson(alpha, uniforms):
    threshold = math.exp(-alpha)
    product = 1.0
    count = 0
    steps = []
    for u in uniforms:
        product *= u
        steps.append((u, product))
        if product >= threshold:
            count += 1
        else:
            return count, threshold, steps
    return count, threshold, steps


def weibull(u, scale, shape):
    return scale * (-math.log(1 - u)) ** (1 / shape)


def erlang_single_log(k, rate, rng):
    product = 1.0
    for _ in range(k):
        product *= rng.random()
    return -math.log(product) / rate


def main():
    radius, angle, z1, z2 = box_muller(U[0], U[1])
    mu, sigma = 50, 8
    print("a) Box-Muller with U(1) = 0.25, U(2) = 0.60")
    print(f"   radius = {radius:.4f}, angle = {angle:.4f} rad")
    print(f"   Z1 = {z1:.4f}, Z2 = {z2:.4f}")
    print(f"   X1 = {mu + sigma * z1:.3f}, X2 = {mu + sigma * z2:.3f}  (N(50, 64))")

    count, threshold, steps = poisson(1.5, U[2:])
    print()
    print(f"b) Poisson, alpha = 1.5, threshold = {threshold:.4f}")
    for i, (u, p) in enumerate(steps, start=1):
        verdict = "continue" if p >= threshold else "stop"
        print(f"   step {i}: U = {u:.2f}, product = {p:.5f} -> {verdict}")
    print(f"   N = {count}")

    rng = random.Random(751)
    alpha_w, beta_w = 8, 2
    sample = [weibull(rng.random(), alpha_w, beta_w) for _ in range(50000)]
    theory = alpha_w * math.gamma(1 + 1 / beta_w)
    print()
    print("c) Weibull X = alpha * (-ln(1 - U))^(1/beta)")
    print(f"   check, alpha = 8, beta = 2: sample mean = {sum(sample) / len(sample):.4f}, theory = {theory:.4f}")
    k, rate = 3, 0.5
    erlang = [erlang_single_log(k, rate, rng) for _ in range(50000)]
    print(f"   Erlang k = 3, rate = 0.5: sample mean = {sum(erlang) / len(erlang):.4f}, theory = {k / rate:.4f}")


if __name__ == "__main__":
    main()
