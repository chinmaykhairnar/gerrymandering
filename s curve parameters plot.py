import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

# Define the sigmoid function
def logistic_model(p, k, p0):
    return 1 / (1 + np.exp(-k * (p - p0)))

# Assume 'p_values' and 'pa_observed' are from your simulation
# (Using N=51 for a clear curve)
popt, _ = curve_fit(logistic_model, p_values, pa_observed, p0=[20, 0.5])
k_fit, p0_fit = popt

# Plotting the regression
plt.scatter(p_values, pa_observed, label='Simulated Data', color='red', alpha=0.5)
plt.plot(p_values, logistic_model(p_values, *popt), label=f'Logistic Fit (k={k_fit:.2f})', color='blue')
plt.title('Regression Fit for the S-Curve (N=51)')
plt.legend()
plt.show()