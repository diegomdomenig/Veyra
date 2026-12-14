# dx_hf_liquidity_shock

Minus the rise of 5-minute price impact (|r| on sqrt dollar volume, to 15:30): mean over S sessions / mean of the 252 before [S=21, rank].

Family D, catalogue idea M9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 2.90 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, best half-life | 0.35 |
| **Sharpe, net of 5 bps/side** | **0.10** |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year | 0.58% / 0.42% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 94% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.25 | -0.31 | 0.06 | 0.03 | 0.06 | 0.12 | 0.78 | 0.09 | 0.36 | 0.15 | -0.27 | -0.34 | -0.29 | -0.32 | 0.19 | 0.78 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.22 | -1.02% | 1.33% | 10.5% |
| 2 | -0.16 | 0.25 | -0.42% | 0.80% | 6.3% |
| 5 | -0.04 | 0.30 | -0.11% | 0.64% | 5.0% |
| 10 | 0.04 | 0.33 | 0.10% | 0.52% | 4.2% |
| 20 | 0.10 | 0.35 | 0.28% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.51 | 0.51 | 0.52 | 0.53 | 0.55 | 0.57 | 0.59 | 0.60 | 0.61 | 0.62 | 0.62 | 0.63 | 0.63 | 0.64 | 0.66 | 0.66 | 0.67 | 0.68 | 0.68 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.84 | 0.21 | -0.04 |
| 2013 | 0.67 | 1.16 | 0.79 |
| 2014 | 0.65 | 1.00 | 0.63 |
| 2015 | 1.54 | 1.62 | 1.43 |
| 2016 | -0.92 | -1.52 | -1.75 |
| 2017 | 0.28 | 0.23 | -0.05 |
| 2018 | 0.68 | 0.94 | 0.67 |
| 2019 | 0.33 | -0.22 | -0.41 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.65 | 0.55 |
