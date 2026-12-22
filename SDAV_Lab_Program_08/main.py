import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.stattools import adfuller
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
import warnings; warnings.filterwarnings('ignore')

np.random.seed(42)
n = 72
dates = pd.date_range('2018-01-01', periods=n, freq='MS')
t = np.arange(n)
ts = pd.Series(100 + 0.8*t + 20*np.sin(2*np.pi*t/12)
               + np.random.normal(0,5,n), index=dates)

# --- DECOMPOSITION ---
decomp = seasonal_decompose(ts, model='additive', period=12)
print('Additive Decomposition:')
print(f'  Trend range  : {decomp.trend.dropna().min():.2f} to {decomp.trend.dropna().max():.2f}')
print(f'  Seasonal min : {decomp.seasonal.min():.2f}')
print(f'  Residual std : {decomp.resid.dropna().std():.4f}')
decomp.plot(); plt.tight_layout(); plt.show()

# --- MOVING AVERAGE ---
for w in [3, 6, 12]:
    ma = ts.rolling(w).mean()
    rmse = np.sqrt(np.mean((ts[w-1:]-ma[w-1:])**2))
    print(f'MA({w:>2}): RMSE = {rmse:.4f}')

# --- EXPONENTIAL SMOOTHING ---
hw = ExponentialSmoothing(ts, seasonal='add', trend='add',
                          seasonal_periods=12).fit()
rmse_hw = np.sqrt(np.mean((ts - hw.fittedvalues)**2))
print(f'Holt-Winters Additive RMSE = {rmse_hw:.4f}')

# --- STATIONARITY TEST ---
def adf_test(s, name):
    r = adfuller(s.dropna(), autolag='AIC')
    print(f'{name}: ADF={r[0]:.4f}, p={r[1]:.4f}',
          '-> Stationary' if r[1]<0.05 else '-> NOT Stationary')

adf_test(ts, 'Original')
adf_test(ts.diff(1), '1st Difference')

# --- ACF & PACF ---
fig, axes = plt.subplots(1,2,figsize=(12,4))
plot_acf(ts.diff(1).dropna(),  lags=20, ax=axes[0])
plot_pacf(ts.diff(1).dropna(), lags=20, ax=axes[1], method='ywm')
plt.tight_layout(); plt.show()

# --- ARIMA MODEL ---
train, test = ts[:-12], ts[-12:]
model = ARIMA(train, order=(1,1,1),
              seasonal_order=(1,1,1,12)).fit()
print(f'AIC = {model.aic:.4f}, BIC = {model.bic:.4f}')

forecast = model.forecast(12)
rmse = np.sqrt(np.mean((test.values - forecast.values)**2))
mape = np.mean(np.abs((test.values-forecast.values)/test.values))*100
print(f'RMSE = {rmse:.4f}, MAPE = {mape:.2f}%')

# Forecast plot
plt.figure(figsize=(12,5))
plt.plot(train, 'b-', label='Train')
plt.plot(test,  'g-', lw=2, label='Actual')
plt.plot(forecast,'r--', lw=2, label='Forecast')
plt.title(f'ARIMA Forecast  RMSE={rmse:.2f}  MAPE={mape:.1f}%')
plt.legend(); plt.tight_layout(); plt.show()