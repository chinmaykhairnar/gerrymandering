# Parliamentary Seat Simulation: Gerrymandering and Stochastic Analysis

**Course:** IE 102: Introduction to Industrial Engineering, IIT Bombay
**Author:** Chinmay Khairnar
**Date:** April 2026

A simulation and statistical study of a simplified 21-seat parliament, where each state is one seat and contains `N` voters. The project models how voter support turns into seat-win probability, fits a logistic (sigmoid) curve to that relationship, and builds a chi-square style audit to flag possible gerrymandering ("cracking" and "packing").

---

## Project Idea

1. Each voter picks Party A with probability `p` (Party B with `1 - p`).
2. Votes for Party A in a state follow `Binomial(N, p)`.
3. Party A wins the seat if it gets more than `N/2` votes:

   `P_a = sum_{x = floor(N/2)+1}^{N} C(N, x) p^x (1-p)^(N-x)`

4. As `N` grows, `P_a` vs. `p` approaches a sigmoid:

   `f(p) = 1 / (1 + exp(-k (p - 0.5)))`

5. Matching the sigmoid slope at `p = 0.5` to the Normal approximation gives the steepness:

   `k = sqrt(32 N / pi) ≈ 3.1915 * sqrt(N)`

6. A **hybrid chi-square audit** compares observed seat outcomes with the outcomes expected from `f(p)` to detect suspicious maps.

---

## Repository Contents

| File | Description |
|---|---|
| `Gerrymandering_statistical_analysis.pdf` | Full written report: model, derivation of `k`, 95% win-support table, audit method, numerical example |
| `voters_in_state.py` | Simulates a single state's election with one binomial draw and reports votes, winner and margin |
| `Code_for_Pa.py` | Monte Carlo estimate of `P_a` vs. `p` for `N = 11, 21, 31, 41, 51`; produces the S-curve figure |
| `s_curve_parameters_plot.py` | Fits the logistic model to simulated `(p, P_a)` data with `scipy.optimize.curve_fit` and plots the fit |
| `S_curves_for__states.png` | Output figure: win probability vs. voter support for each `N` |

---

## Requirements

- Python 3.8+
- `numpy`
- `matplotlib`
- `scipy`

```bash
pip install numpy matplotlib scipy
```

---

## How to Run

### 1. Simulate a single state

```bash
python voters_in_state.py
```

Edit `N` and `p` at the bottom of the file. Default is `N = 100000`, `p = 0.52`.

### 2. Generate the S-curves

```bash
python Code_for_Pa.py
```

For each `N` in `[11, 21, 31, 41, 51]` and 100 values of `p` in `[0, 1]`, it runs 10,000 simulated states and records the fraction won by Party A.

### 3. Fit the logistic curve

`s_curve_parameters_plot.py` expects two arrays, `p_values` and `pa_observed`, to already exist. They are **not defined inside the script**, so either:

- copy the fitting code into `Code_for_Pa.py` after the simulation loop and use that `N`'s results, or
- save the arrays from the simulation and load them at the top of the fitting script.

---

## Key Results

**Steepness grows with the square root of N:** `k ≈ 3.1915 * sqrt(N)`. For `N = 100`, `k ≈ 31.92`.

**Support needed for a 95% chance of winning a seat** (`p ≈ 0.5 + 0.8225 / sqrt(N)`):

| N | Required support (p) |
|---|---|
| 11 | 74.8% |
| 21 | 68.0% |
| 31 | 64.8% |
| 41 | 62.8% |
| 51 | 61.5% |

---

## The Audit: 20-60-20 Hybrid Model

The 21 seats are sorted by voter support and split into three zones:

- **Safe tails (8 seats):** the 4 lowest and 4 highest seats, tested individually to flag *packing*.
- **Battleground bucket (13 seats):** the middle seats, pooled into one aggregate to smooth out single-race noise and expose *cracking*.

Test statistic:

```
chi2_total = sum_{i in Safe} (O_i - E_i)^2 / (E_i (1 - E_i))
           + 13 * (O_mid - E_mid)^2 / (E_mid * (1 - E_mid / 13))
```

where `E_i = f(p_i)` and `E_mid = sum f(p_i)` over the 13 battleground seats.

**Worked example (`N = 100`):** a map where Party A wins every battleground seat gives `chi2_total ≈ 91.03`, far above the critical value `chi2_{0.05, 21} = 32.67`, so the null hypothesis of a natural stochastic outcome is rejected.

---

## Known Limitations and Notes

- **Comment mismatch in `Code_for_Pa.py`:** a comment says "Simulate 1000 states" but `trials = 10000`.
- **Missing inputs in `s_curve_parameters_plot.py`:** see "Fit the logistic curve" above. Its `curve_fit` initial guess `[20, 0.5]` and the fitted `p0` also differ from the report, which fixes `p0 = 0.5`.
- **Fixed midpoint:** the model assumes `p0 = 0.5` (both parties symmetric).
- **Ad hoc scaling:** multiplying the bucket term by 13 and using `df = 21` is a design choice in the report, not a standard chi-square result. The audit is a screening heuristic, not a formal proof of gerrymandering.
- **Normal approximation:** the formula for `k` is most accurate for large `N`; for small `N` (e.g. 11) the discrete binomial differs visibly from the sigmoid.
- **Random seed:** none is set, so simulated curves vary slightly between runs. Add `np.random.seed(...)` for reproducibility.

---

## Possible Extensions

- Fit `k` for each `N` and compare against `sqrt(32N/pi)`.
- Calibrate the audit's null distribution by Monte Carlo instead of relying on `df = 21`.
- Test the audit on maps with realistic mixes of cracking and packing.
- Vary the number of seats and the tail/bucket split.
