Q = ["q0", "q5", "q10", "q15", "q20", "q25"]
SIGMA = ["c5", "c10"]
START = "q0"
FINAL = {"q20", "q25"}

DELTA = {
    ("q0", "c5"): "q5", ("q0", "c10"): "q10",
    ("q5", "c5"): "q10", ("q5", "c10"): "q15",
    ("q10", "c5"): "q15", ("q10", "c10"): "q20",
    ("q15", "c5"): "q20", ("q15", "c10"): "q25",
    ("q20", "c5"): "q5", ("q20", "c10"): "q10",
    ("q25", "c5"): "q5", ("q25", "c10"): "q10",
}

OUTPUT = {
    "q0": "Insert Rs 20",
    "q5": "Insert Rs 15",
    "q10": "Insert Rs 10",
    "q15": "Insert Rs 5",
    "q20": "Dispense pass",
    "q25": "Dispense pass, return Rs 5",
}


def run_machine(coins):
    state = START
    trace = [state]
    for coin in coins:
        state = DELTA[(state, coin)]
        trace.append(state)
    return trace


def nasch_step(positions, speeds, length, v_max, dawdlers):
    count = len(positions)
    log = {}

    speeds = [min(v + 1, v_max) for v in speeds]
    log["accelerate"] = list(speeds)

    gaps = []
    for i in range(count):
        ahead = positions[(i + 1) % count]
        gaps.append((ahead - positions[i]) % length)
    speeds = [min(v, d - 1) for v, d in zip(speeds, gaps)]
    log["gaps"] = gaps
    log["brake"] = list(speeds)

    speeds = [max(v - 1, 0) if i in dawdlers else v for i, v in enumerate(speeds)]
    log["randomise"] = list(speeds)

    positions = [(x + v) % length for x, v in zip(positions, speeds)]
    log["move"] = list(positions)
    return positions, speeds, log


def main():
    print("a) DFA M = (Q, Sigma, delta, q0, F)")
    print("   Q     =", Q)
    print("   Sigma =", SIGMA)
    print("   q0    =", START, " F =", sorted(FINAL))
    print(f"   {'state':<7}{'c5':<7}{'c10':<7}output")
    for s in Q:
        print(f"   {s:<7}{DELTA[(s, 'c5')]:<7}{DELTA[(s, 'c10')]:<7}{OUTPUT[s]}")
    print()
    for coins in (["c10", "c10"], ["c5", "c5", "c10"], ["c10", "c5", "c10"], ["c5", "c10", "c10"]):
        trace = run_machine(coins)
        print(f"   {coins} -> {' -> '.join(trace)} : {OUTPUT[trace[-1]]}")

    positions, speeds = [1, 5, 9], [3, 2, 4]
    new_positions, new_speeds, log = nasch_step(positions, speeds, 12, 4, {1})
    print()
    print("c) Nagel-Schreckenberg, 12 cells, v_max = 4, only vehicle 2 dawdles")
    print("   start      : cells", positions, "speeds", speeds)
    print("   accelerate :", log["accelerate"])
    print("   gaps d     :", log["gaps"])
    print("   brake      :", log["brake"])
    print("   randomise  :", log["randomise"])
    print("   move       : cells", log["move"], "speeds", new_speeds)


if __name__ == "__main__":
    main()
