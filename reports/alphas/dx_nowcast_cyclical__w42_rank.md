# dx_nowcast_cyclical__w42_rank

GDPNow revisions summed over 42 sessions (scaled by their expanding RMS) x 252-session beta of the SIC2-relative return on XLI minus XLP (from 2014-05 only) [w=42, rank].

Family D, catalogue idea R10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.26 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, best half-life | -0.08 |
| **Sharpe, net of 5 bps/side** | **-0.75** |
| Sharpe, net, traded one session later | -0.77 |
| Sharpe, net of the cost model ($100M) | -1.35 |
| annual return, net of 5 bps | -1.64% |
| daily turnover | 10.3% |
| cost-model cost a year | 2.68% |
| long leg / short leg excess return a year | 0.11% / -0.27% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 61% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.01 | 0.05 | 0.01 | 0.01 | 0.07 | 0.05 | 0.03 | 0.08 | -0.06 | -0.06 | -0.01 | -0.06 | -0.00 | 0.05 | 0.02 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | 0.04 | -1.87% | 1.78% | 14.1% |
| 2 | -0.75 | -0.08 | -1.64% | 1.30% | 10.3% |
| 5 | -0.77 | -0.25 | -1.64% | 0.94% | 7.5% |
| 10 | -0.89 | -0.47 | -1.90% | 0.73% | 5.8% |
| 20 | -1.00 | -0.68 | -2.18% | 0.54% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | 0.01 | 0.09 | 0.02 | -0.08 | -0.22 | -0.34 | -0.37 | -0.25 | -0.17 | -0.07 | -0.04 | -0.08 | -0.19 | -0.26 | -0.19 | -0.10 | -0.18 | -0.16 | -0.21 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | nan | n/a | n/a |
| 2014 | 0.15 | -0.72 | -1.80 |
| 2015 | -0.77 | -0.69 | -1.40 |
| 2016 | 0.19 | 0.34 | -0.17 |
| 2017 | 0.66 | 1.73 | 0.85 |
| 2018 | -0.13 | -1.00 | -2.12 |
| 2019 | -0.36 | -0.43 | -1.25 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.07 | -0.07 |
