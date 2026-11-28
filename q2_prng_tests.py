import math

SEQUENCE = [0.32, 0.58, 0.74, 0.89, 0.45, 0.61, 0.23, 0.14, 0.67, 0.82,
            0.91, 0.50, 0.38, 0.71, 0.85, 0.42, 0.19, 0.63, 0.77, 0.28]
CHI_CRITICAL = 7.815
Z_CRITICAL = 1.96


def chi_square(sample, classes):
    expected = len(sample) / classes
    counts = [0] * classes
    for x in sample:
        counts[min(int(x * classes), classes - 1)] += 1
    statistic = sum((o - expected) ** 2 / expected for o in counts)
    return counts, expected, statistic


def runs_up_down(sample):
    signs = ["+" if b > a else "-" for a, b in zip(sample, sample[1:])]
    runs = 1 + sum(1 for x, y in zip(signs, signs[1:]) if x != y)
    n = len(sample)
    mean = (2 * n - 1) / 3
    variance = (16 * n - 29) / 90
    z = (runs - mean) / math.sqrt(variance)
    return signs, runs, mean, variance, z


def main():
    counts, expected, chi = chi_square(SEQUENCE, 4)
    print("a) Chi-square uniformity test")
    for i, o in enumerate(counts):
        low = i * 0.25
        print(f"   [{low:.2f}, {low + 0.25:.2f}) : O = {o}, E = {expected:.0f}, (O-E)^2/E = {(o - expected) ** 2 / expected:.2f}")
    print(f"   chi-square statistic = {chi:.3f}, critical = {CHI_CRITICAL}")
    print("   Reject H0" if chi > CHI_CRITICAL else "   Fail to reject H0")

    signs, runs, mean, variance, z = runs_up_down(SEQUENCE)
    print()
    print("b) Runs up and down test")
    print("   signs:", " ".join(signs))
    print(f"   runs a = {runs}, E[a] = {mean:.4f}, Var[a] = {variance:.4f}")
    print(f"   Z0 = {z:.4f}, critical = {Z_CRITICAL}")
    print("   Reject H0" if abs(z) > Z_CRITICAL else "   Fail to reject H0")


if __name__ == "__main__":
    main()
