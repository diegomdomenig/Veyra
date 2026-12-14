# dx_own_press_liqbook

Holder pressure, each holder weighted by the stock's book weight x its liquidity percentile in the book: 21-session book return; orthogonalised [w=21, rank].

Family D, catalogue idea O2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.32 |
| IC t-stat (Newey-West, 10 lags) | 3.61 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.40 |
| Sharpe, gross, best half-life | 1.12 |
| **Sharpe, net of 5 bps/side** | **0.50** |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.33 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 6.5% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year | 1.21% / 0.70% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.08 | -0.02 | 0.01 | 0.04 | -0.01 | 0.01 | 0.11 | 0.02 | -0.02 | -0.00 | -0.04 | -0.08 | -0.04 | 0.03 | 0.03 | 0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.10 | 1.40 | -1.85% | 3.95% | 31.3% |
| 2 | -0.03 | 1.22 | -0.06% | 1.83% | 14.5% |
| 5 | 0.26 | 1.20 | 0.43% | 1.32% | 10.4% |
| 10 | 0.41 | 1.18 | 0.69% | 1.04% | 8.3% |
| 20 | 0.50 | 1.12 | 0.85% | 0.82% | 6.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.31 | 0.23 | 0.22 | 0.25 | 0.20 | 0.16 | 0.17 | 0.17 | 0.13 | 0.11 | 0.12 | 0.10 | 0.20 | 0.18 | 0.16 | 0.10 | 0.12 | 0.09 | 0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.44 | 1.33 | 0.61 |
| 2013 | 0.71 | 1.24 | 0.48 |
| 2014 | 0.77 | 1.34 | 0.71 |
| 2015 | 0.05 | 0.45 | -0.23 |
| 2016 | 0.33 | 1.41 | 0.89 |
| 2017 | -0.27 | 0.83 | 0.19 |
| 2018 | 0.71 | 2.19 | 1.60 |
| 2019 | 0.35 | 0.26 | -0.32 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.36 | 0.41 |
