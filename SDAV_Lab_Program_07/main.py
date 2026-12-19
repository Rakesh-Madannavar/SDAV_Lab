import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
import pandas as pd

np.random.seed(42)

def show_result(name, stat, p, alpha=0.05):
    print(f'{name}: stat={stat:.4f}, p={p:.4f}')
    print(f'  -> {"REJECT H0" if p<alpha else "FAIL TO REJECT H0"} (α={alpha})')

# --- ONE-SAMPLE t-TEST ---
scores = np.array([72,68,75,80,65,70,78,74,69,73,77,71])
t_stat, p_val = stats.ttest_1samp(scores, popmean=70)
show_result('One-Sample t-Test (μ₀=70)', t_stat, p_val)
print(f'  df={len(scores)-1}, x̄={scores.mean():.4f}, s={scores.std(ddof=1):.4f}')

# --- TWO-SAMPLE t-TEST ---
A = np.array([85,80,78,92,88,76,82,79,90,84])
B = np.array([78,75,70,85,80,72,77,73,83,76])
t2, p2 = stats.ttest_ind(A, B, equal_var=True)
show_result('Two-Sample t-Test', t2, p2)

# --- PAIRED t-TEST ---
before = np.array([140,138,145,150,142,148,135,155,143,137])
after  = np.array([132,130,138,145,136,140,128,148,135,130])
t_p, p_p = stats.ttest_rel(after, before)
show_result('Paired t-Test', t_p, p_p/2)  # one-tailed
print(f'  Mean diff = {(after-before).mean():.4f}')

# --- CHI-SQUARE GOODNESS OF FIT ---
observed = np.array([52,48,45,55,60,40])   # Dice rolls
expected = np.full(6, 300/6)
chi2, p_chi = stats.chisquare(observed, expected)
show_result('Chi-Square GoF (Dice Fairness)', chi2, p_chi)
print(f'  Critical value (df=5, α=0.05) = {stats.chi2.ppf(0.95,5):.4f}')

# --- CHI-SQUARE TEST OF INDEPENDENCE ---
table = np.array([[30,170],[70,130]])  # Vaccine vs Infection
chi2_i, p_i, dof, expected_i = stats.chi2_contingency(table)
show_result(f'Chi-Square Independence (df={dof})', chi2_i, p_i)
v = np.sqrt(chi2_i / (table.sum() * (min(table.shape)-1)))
print(f"  Cramer's V = {v:.4f}")

# --- VISUALIZATION ---
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

# t-Distribution comparison
xv = np.linspace(-5,5,300)
axes[0].plot(xv, stats.norm.pdf(xv),'k-',lw=2,label='Normal Z')
for df,c in [(2,'red'),(5,'blue'),(30,'green')]:
    axes[0].plot(xv, stats.t.pdf(xv,df),'--',lw=2,color=c,label=f't(df={df})')
axes[0].legend(); axes[0].set_title('t vs Normal Distribution')

# Paired t-test visualization
idx = np.arange(1,len(before)+1)
axes[1].plot(idx,before,'b-o',label='Before',lw=2)
axes[1].plot(idx,after,'r-s',label='After',lw=2)
for i in range(len(before)):
    axes[1].plot([i+1,i+1],[before[i],after[i]],'gray',alpha=0.5)
axes[1].legend(); axes[1].set_title('Paired t-Test: Blood Pressure')

# Chi-square GoF
xi = np.arange(6)
axes[2].bar(xi-0.2, observed, width=0.4, label='Observed', color='steelblue')
axes[2].bar(xi+0.2, expected, width=0.4, label='Expected', color='salmon')
axes[2].set_title(f'GoF: Dice  χ²={chi2:.3f} p={p_chi:.3f}')
axes[2].legend()

plt.tight_layout(); plt.show()


import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
import pandas as pd

np.random.seed(42)

def show_result(name, stat, p, alpha=0.05):
    print(f'{name}: stat={stat:.4f}, p={p:.4f}')
    print(f'  -> {"REJECT H0" if p<alpha else "FAIL TO REJECT H0"} (α={alpha})')

# --- ONE-SAMPLE t-TEST ---
scores = np.array([72,68,75,80,65,70,78,74,69,73,77,71])
t_stat, p_val = stats.ttest_1samp(scores, popmean=70)
show_result('One-Sample t-Test (μ₀=70)', t_stat, p_val)
print(f'  df={len(scores)-1}, x̄={scores.mean():.4f}, s={scores.std(ddof=1):.4f}')

# --- TWO-SAMPLE t-TEST ---
A = np.array([85,80,78,92,88,76,82,79,90,84])
B = np.array([78,75,70,85,80,72,77,73,83,76])
t2, p2 = stats.ttest_ind(A, B, equal_var=True)
show_result('Two-Sample t-Test', t2, p2)

# --- PAIRED t-TEST ---
before = np.array([140,138,145,150,142,148,135,155,143,137])
after  = np.array([132,130,138,145,136,140,128,148,135,130])
t_p, p_p = stats.ttest_rel(after, before)
show_result('Paired t-Test', t_p, p_p/2)  # one-tailed
print(f'  Mean diff = {(after-before).mean():.4f}')

# --- CHI-SQUARE GOODNESS OF FIT ---
observed = np.array([52,48,45,55,60,40])   # Dice rolls
expected = np.full(6, 300/6)
chi2, p_chi = stats.chisquare(observed, expected)
show_result('Chi-Square GoF (Dice Fairness)', chi2, p_chi)
print(f'  Critical value (df=5, α=0.05) = {stats.chi2.ppf(0.95,5):.4f}')

# --- CHI-SQUARE TEST OF INDEPENDENCE ---
table = np.array([[30,170],[70,130]])  # Vaccine vs Infection
chi2_i, p_i, dof, expected_i = stats.chi2_contingency(table)
show_result(f'Chi-Square Independence (df={dof})', chi2_i, p_i)
v = np.sqrt(chi2_i / (table.sum() * (min(table.shape)-1)))
print(f"  Cramer's V = {v:.4f}")

# --- VISUALIZATION ---
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

# t-Distribution comparison
xv = np.linspace(-5,5,300)
axes[0].plot(xv, stats.norm.pdf(xv),'k-',lw=2,label='Normal Z')
for df,c in [(2,'red'),(5,'blue'),(30,'green')]:
    axes[0].plot(xv, stats.t.pdf(xv,df),'--',lw=2,color=c,label=f't(df={df})')
axes[0].legend(); axes[0].set_title('t vs Normal Distribution')

# Paired t-test visualization
idx = np.arange(1,len(before)+1)
axes[1].plot(idx,before,'b-o',label='Before',lw=2)
axes[1].plot(idx,after,'r-s',label='After',lw=2)
for i in range(len(before)):
    axes[1].plot([i+1,i+1],[before[i],after[i]],'gray',alpha=0.5)
axes[1].legend(); axes[1].set_title('Paired t-Test: Blood Pressure')

# Chi-square GoF
xi = np.arange(6)
axes[2].bar(xi-0.2, observed, width=0.4, label='Observed', color='steelblue')
axes[2].bar(xi+0.2, expected, width=0.4, label='Expected', color='salmon')
axes[2].set_title(f'GoF: Dice  χ²={chi2:.3f} p={p_chi:.3f}')
axes[2].legend()

plt.tight_layout(); plt.show()