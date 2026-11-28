import q1_inventory
import q2_prng_tests
import q3_variates
import q4_models
import q5_analysis

SECTIONS = [
    ("Question 1", q1_inventory),
    ("Question 2", q2_prng_tests),
    ("Question 3", q3_variates),
    ("Question 4", q4_models),
    ("Question 5", q5_analysis),
]


def main():
    for title, module in SECTIONS:
        print("=" * 60)
        print(title)
        print("=" * 60)
        module.main()
        print()


if __name__ == "__main__":
    main()
