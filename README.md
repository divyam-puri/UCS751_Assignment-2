# UCS751: Modeling and Simulation - Assignment 2

| | |
|---|---|
| **Name** | Divyam Puri |
| **Roll Number** | 102483023 |
| **Sub-Group** | 4C31 |

## Overview

This repository contains the solutions to Assignment 2 of UCS751 (Modeling and Simulation). Every numerical result in the written answers is produced by the Python scripts here, so the working can be reproduced and checked.

## Project Structure

```
ucs751_assignment2/
├── README.md
├── solutions.pdf
├── requirements.txt
├── run_all.py
├── output.txt
├── q1_inventory.py
├── q2_prng_tests.py
├── q3_variates.py
├── q4_models.py
└── q5_analysis.py
```

| File | Covers |
|---|---|
| `q1_inventory.py` | 12-day (M, N) = (12, 4) periodic review simulation, service level and total cost |
| `q2_prng_tests.py` | Chi-square uniformity test and runs up-and-down test on the 20-number sequence |
| `q3_variates.py` | Box-Muller normal variates, Poisson variate, Weibull and single-logarithm Erlang generators |
| `q4_models.py` | Parking-machine DFA with output table, and one Nagel-Schreckenberg update step |
| `q5_analysis.py` | Batch-means confidence interval and a numerical check of the antithetic-variates variance formula |
| `solutions.pdf` | Full written answers, including the theory parts |
| `output.txt` | Captured output of `run_all.py` |

## Requirements

- Python 3.8 or newer
- No third-party packages (standard library only)

## Running

Run everything:

```
python run_all.py
```

Or run a single question:

```
python q1_inventory.py
python q2_prng_tests.py
python q3_variates.py
python q4_models.py
python q5_analysis.py
```

`q3_variates.py` and `q5_analysis.py` use fixed random seeds for their sanity checks, so the output is repeatable.

## Assumptions

- Question 1: the order placed at the end of day 12 (lead time 0, arriving on day 13) is counted as an order placed within the 12-day window, so ordering cost covers 3 orders.
- Question 4(c): the gap d is the cell distance to the next vehicle ahead (wrapping around the ring), and braking sets v = min(v, d - 1).
