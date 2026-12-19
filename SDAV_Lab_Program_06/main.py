# Import the necessary libraries
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

np.random.seed(42)
mu, sigma = 50, 10
population = np.random.normal(mu, sigma, 100000)

# --- SAMPLING DISTRIBUTION ---
print('n       Theoretical SE   Simulated SE')
for n in [5, 10, 30, 50, 100]:
    means = [np.mean(np.random.choice(population,n)) for _ in range(3000)]
    print(f'{n:<8}{sigma/np.sqrt(n):<18.6f}{np.std(means):.6f}')

# --- CONFIDENCE INTERVALS (CI) ---
sample = np.random.normal(mu, sigma, 100)
x_bar = np.mean(sample)
se    = sigma / np.sqrt(len(sample))
print(f'Sample mean = {x_bar:.4f}')

for conf, z in [(90,1.645),(95,1.960),(99,2.576)]:
    lo, hi = x_bar - z*se, x_bar + z*se
    print(f'{conf}% CI: ({lo:.4f}, {hi:.4f}) | Width={hi-lo:.4f}')

# --- ONE-SAMPLE Z-TEST ---
sample2 = np.random.normal(52, 10, 50)
mu0, sigma0 = 50, 10
z_stat = (np.mean(sample2)-mu0)/(sigma0/np.sqrt(len(sample2)))
p_two  = 2*(1 - stats.norm.cdf(abs(z_stat)))
print(f'Z = {z_stat:.4f},  p-value = {p_two:.4f}')
print('Decision:', 'REJECT H0' if p_two<0.05 else 'FAIL TO REJECT H0')

# --- Z-TEST FOR PROPORTION ---
n_p, x_p, p0 = 200, 90, 0.40
p_hat = x_p / n_p
z_p   = (p_hat - p0) / np.sqrt(p0*(1-p0)/n_p)
p_val = 2*(1-stats.norm.cdf(abs(z_p)))
print(f'Proportion Z = {z_p:.4f},  p = {p_val:.4f}')

# --- VISUALIZATION ---
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

# Sampling distributions
for n, col in zip([5,10,30,100],['red','blue','green','purple']):
    means = [np.mean(np.random.choice(population,n)) for _ in range(3000)]
    axes[0].hist(means, bins=50, density=True, alpha=0.5, label=f'n={n}', color=col)
axes[0].set_title('Sampling Distributions of X̄')
axes[0].legend()

# Z-test region
x_z = np.linspace(-4,4,300)
axes[1].plot(x_z, stats.norm.pdf(x_z), 'b-', lw=2)
axes[1].fill_between(x_z, stats.norm.pdf(x_z), where=(np.abs(x_z)>=1.96),
                     alpha=0.4, color='red', label='α=0.05 region')
axes[1].axvline(z_stat, color='green', linestyle='--', lw=2, label=f'Z={z_stat:.2f}')
axes[1].set_title('Z-Test Distribution')
axes[1].legend()

# SE vs n
n_vals = np.arange(5,201,5)
axes[2].plot(n_vals, sigma/np.sqrt(n_vals), 'b-o', ms=4, lw=2)
axes[2].set_title('Standard Error vs Sample Size')
axes[2].set_xlabel('n'); axes[2].set_ylabel('SE')

plt.tight_layout(); plt.show()