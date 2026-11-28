M = 12
N = 4
START_STOCK = 12
DEMANDS = [4, 2, 3, 2, 3, 4, 1, 2, 5, 3, 2, 1]
LEAD_TIMES = {4: 1, 8: 2, 12: 0}
ORDER_COST = 120
HOLDING_COST = 3
SHORTAGE_COST = 25


def simulate():
    arrivals = {}
    ending = START_STOCK
    rows = []
    for day, demand in enumerate(DEMANDS, start=1):
        received = arrivals.get(day, 0)
        beginning = ending + received
        shortage = max(0, demand - beginning)
        ending = max(0, beginning - demand)
        order = None
        if day % N == 0:
            on_order = sum(q for d, q in arrivals.items() if d > day)
            quantity = M - ending - on_order
            lead = LEAD_TIMES[day]
            arrival_day = day + lead + 1
            arrivals[arrival_day] = arrivals.get(arrival_day, 0) + quantity
            order = (quantity, lead, arrival_day)
        rows.append({
            "day": day,
            "received": received,
            "beginning": beginning,
            "demand": demand,
            "ending": ending,
            "shortage": shortage,
            "order": order,
        })
    return rows


def summarise(rows):
    days = len(rows)
    total_demand = sum(r["demand"] for r in rows)
    total_short = sum(r["shortage"] for r in rows)
    unit_days = sum(r["ending"] for r in rows)
    orders = sum(1 for r in rows if r["order"])
    ordering = orders * ORDER_COST
    holding = unit_days * HOLDING_COST
    shortage = total_short * SHORTAGE_COST
    return {
        "avg_ending": unit_days / days,
        "unit_days": unit_days,
        "total_demand": total_demand,
        "total_short": total_short,
        "service_level": (total_demand - total_short) / total_demand,
        "orders": orders,
        "ordering": ordering,
        "holding": holding,
        "shortage": shortage,
        "total_cost": ordering + holding + shortage,
    }


def main():
    rows = simulate()
    print(f"{'Day':>4}{'Recv':>6}{'Begin':>7}{'Dem':>5}{'End':>5}{'Short':>7}   Order (Q, L)")
    for r in rows:
        order = "-" if r["order"] is None else f"Q={r['order'][0]}, L={r['order'][1]} (arrives day {r['order'][2]})"
        received = r["received"] if r["received"] else "-"
        print(f"{r['day']:>4}{str(received):>6}{r['beginning']:>7}{r['demand']:>5}{r['ending']:>5}{r['shortage']:>7}   {order}")
    s = summarise(rows)
    print()
    print(f"Total ending inventory : {s['unit_days']} unit-days")
    print(f"Average ending inventory: {s['avg_ending']:.4f} units/day")
    print(f"Total demand / lost    : {s['total_demand']} / {s['total_short']}")
    print(f"Service level          : {s['service_level']:.4f}")
    print(f"Ordering cost          : {s['orders']} x {ORDER_COST} = {s['ordering']}")
    print(f"Holding cost           : {s['unit_days']} x {HOLDING_COST} = {s['holding']}")
    print(f"Shortage cost          : {s['total_short']} x {SHORTAGE_COST} = {s['shortage']}")
    print(f"Total 12-day cost      : {s['total_cost']}")


if __name__ == "__main__":
    main()
