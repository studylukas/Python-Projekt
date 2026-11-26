import numpy as np
import pandas as pd
import yfinance as yf

# 0. Kursdaten laden (Ticker und Zeitraum nach Bedarf anpassen)
TICKER = "AAPL"
df = yf.download(TICKER, start="2015-01-01", end="2025-01-01", auto_adjust=True, progress=False)
df.columns = df.columns.get_level_values(0)  # MultiIndex-Spalten auflösen

# 1. Tägliche Log-Returns berechnen
df["log_return"] = np.log(df["Close"] / df["Close"].shift(1))
returns = df["log_return"].dropna()

# 2. Tägliche Volatilität = Standardabweichung der Tagesrenditen
vol_taeglich = returns.std()

# 3. Auf ein Jahr hochrechnen: × Wurzel aus 252 Handelstagen
vol_jaehrlich = vol_taeglich * np.sqrt(252)

print(f"Tägliche Volatilität:  {vol_taeglich:.2%}")
print(f"Jährliche Volatilität: {vol_jaehrlich:.2%}")

# 4. Durchschnittliche tägliche Rendite (Log-Return)
rendite_taeglich = returns.mean()

# 5. Jährliche Rendite: Log-Returns lassen sich einfach addieren -> × 252
rendite_jaehrlich_log = rendite_taeglich * 252

# 6. In eine "normale" (diskrete) Jahresrendite umrechnen
rendite_jaehrlich = np.exp(rendite_jaehrlich_log) - 1

# 7. Kontrolle: CAGR direkt aus Anfangs- und Endkurs
jahre = (df.index[-1] - df.index[0]).days / 365.25
cagr = (df["Close"].iloc[-1] / df["Close"].iloc[0]) ** (1 / jahre) - 1

print(f"Ø tägliche Rendite:          {rendite_taeglich:.4%}")
print(f"Jährliche Rendite (log):     {rendite_jaehrlich_log:.2%}")
print(f"Jährliche Rendite (diskret): {rendite_jaehrlich:.2%}")
print(f"CAGR (Kontrolle):            {cagr:.2%}")

# ---------- Maximum Drawdown ----------
kurs = df["Close"]
hoechststand = kurs.cummax()                    # bisheriger Höchststand an jedem Tag
drawdown = kurs / hoechststand - 1              # Abstand zum Höchststand
max_dd = drawdown.min()
max_dd_datum = drawdown.idxmin()

# ---------- Value at Risk & Expected Shortfall (historisch, 95 %) ----------
var_95 = returns.quantile(0.05)                 # 5 % schlechteste Tage beginnen hier
es_95 = returns[returns <= var_95].mean()       # Ø Verlust an diesen Tagen

# ---------- CAPM: Beta, Alpha, R² ----------
sp = yf.download("^GSPC", start="2015-01-01", end="2025-01-01", auto_adjust=True, progress=False)
sp.columns = sp.columns.get_level_values(0)
sp_returns = np.log(sp["Close"] / sp["Close"].shift(1)).dropna()

daten = pd.concat([returns, sp_returns], axis=1, join="inner")   # nur gemeinsame Handelstage
daten.columns = ["apple", "markt"]

beta, alpha_taeglich = np.polyfit(daten["markt"], daten["apple"], 1)   # Steigung, Achsenabschnitt
alpha_jaehrlich = alpha_taeglich * 252
r2 = np.corrcoef(daten["markt"], daten["apple"])[0, 1] ** 2

print(f"Maximum Drawdown: {max_dd:.2%} (am {max_dd_datum.date()})")
print(f"VaR 95 %:         {var_95:.2%}")
print(f"ES 95 %:          {es_95:.2%}")
print(f"Beta:             {beta:.2f}")
print(f"Alpha (jährlich): {alpha_jaehrlich:.2%}")
print(f"R²:               {r2:.3f}")