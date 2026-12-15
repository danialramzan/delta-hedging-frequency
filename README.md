# Optimal Rebalancing Frequency in Delta Hedging

How often should the seller of a call option rebalance a Black–Scholes delta hedge when every trade costs money and the volatility used for hedging may be wrong?

A Monte Carlo study plus a real-data calibration by Danial Ramzan, developed from a MATH 448A (stochastic calculus) course project.

![Hedging error, expected cost and the objective J against the number of rebalances](figures/objective.png)

## Key findings

| Question | Result |
|---|---|
| How fast does the fee-free hedging error shrink? | RMSE ≈ σS₀√T / √(8N) (≈ 7.07/√N here), from (dW)² = dt failing at a finite step. Simulated log–log slope −0.487. |
| How fast do trading costs grow? | Like √N, not N (fitted coefficient 31.4 vs theory S₀/π = 31.8). |
| What is the best frequency? | Minimizing J = RMSE + λ·cost gives N* = πσ√T / (√8 λk): 222 from the formula and 252 (daily) in simulation at k = 10 bp. J is flat near the optimum. |
| What does a wrong volatility do? | A wrong constant volatility creates a bias equal to the mispricing; a wrong *timing* of volatility leaves noise that rebalancing cannot remove. |
| Is the market's volatility wrong in practice? | VIX-implied variance exceeded next-month realized S&P 500 variance in 84% of 429 months (1990–2025), by 0.011 on average (Newey–West 95% CI 0.0055 to 0.0164). |
| What does that do to the best frequency? | With model risk calibrated to that data, the error floor is about 1.79 and the best tested frequency falls from 252 to about 96 per year (J flat from about 48 to 126). |

## Run it

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python get_data.py          # downloads the VIX series from FRED
jupyter notebook hedging_frequency.ipynb
```

Run from the repository root (the notebook uses relative `data/` and `figures/` paths). All random number generators are seeded, so with the same inputs and package versions the results reproduce exactly. A full run takes about 15 seconds and under 1 GB of memory on a recent laptop. Tested with Python 3.14.

Everything up to the "Real Data" section runs without any data files; the last two analysis sections stop with a clear message until `data/spx_close.csv` is in place.

## Data

- **VIX:** Cboe Volatility Index, daily close, via FRED series [VIXCLS](https://fred.stlouisfed.org/series/VIXCLS). Downloaded by `get_data.py`.
- **S&P 500 daily closes (not included).** The original analysis used closes from LSEG Workspace under a university licence that does not allow redistribution, so the file is not in this repository. To run the real-data sections, save S&P 500 index daily closes from any source you have access to as `data/spx_close.csv` with columns `date,close` (dates as plain YYYY-MM-DD, no time zone), covering January 1990 to November 2025. Results from other sources may differ slightly.

The saved notebook outputs show results computed from the LSEG closes (summary statistics, and in Figure 6 the monthly cumulative gap between implied and realized variance), not the closes themselves.

## Contents

- `hedging_frequency.ipynb`: the full analysis, with derivations and saved outputs
- `figures/`: figures produced by the notebook
- `get_data.py`: downloads the public input data

## License

MIT (see `LICENSE`). Data are not covered: the VIX series is Cboe data via FRED, and the S&P 500 closes are not included.
