import numpy as np
import matplotlib.pyplot as plt

def run_simulation():
    # N values provided: (11, 21, 31, 41, 51)
    N_values = [11, 21, 31, 41, 51]
    # Range of p (probability of voting for Party A) from 0 to 1
    p_range = np.linspace(0, 1, 100)
    trials = 10000

    plt.figure(figsize=(10, 6))

    for N in N_values:
        pa_results = []
        for p in p_range:
            # Simulate 1000 states: Binomial(N, p)
            # A win occurs if Party A gets more than N/2 votes
            votes_a = np.random.binomial(N, p, trials)
            wins = np.sum(votes_a > N/2)
            pa = wins / trials
            pa_results.append(pa)
        
        plt.plot(p_range, pa_results, label=f'N = {N}')

    # Formatting the plot
    plt.axhline(0.5, color='black', linestyle='--', alpha=0.3)
    plt.axvline(0.5, color='black', linestyle='--', alpha=0.3)
    plt.title('Probability of Winning a Seat ($P_a$) vs. Voter Support ($p$)')
    plt.xlabel('Voter Support for Party A ($p$)')
    plt.ylabel('Probability of Winning the State ($P_a$)')
    plt.legend(title="Voters (N)")
    plt.grid(True, which='both', linestyle=':', alpha=0.5)
    plt.show()

run_simulation()