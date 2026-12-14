# dx_nowcast_cyclical__w10_rank

GDPNow revisions summed over 10 sessions (scaled by their expanding RMS) x 252-session beta of the SIC2-relative return on XLI minus XLP (from 2014-05 only) [w=10, rank].

Family D, catalogue idea R10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 1.23 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, best half-life | 0.82 |
| **Sharpe, net of 5 bps/side** | **-0.57** |
| Sharpe, net, traded one session later | -1.25 |
| Sharpe, net of the cost model ($100M) | -1.88 |
| annual return, net of 5 bps | -1.23% |
| daily turnover | 22.3% |
| cost-model cost a year | 5.95% |
| long leg / short leg excess return a year | 1.06% / 0.70% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 63% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | 0.02 | 0.01 | -0.03 | 0.01 | -0.02 | 0.02 | -0.00 | 0.05 | 0.01 | 0.04 | -0.00 | 0.02 | -0.03 | 0.01 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 0.82 | -1.23% | 2.81% | 22.3% |
| 2 | -0.81 | 0.26 | -1.75% | 2.13% | 16.9% |
| 5 | -0.87 | -0.04 | -1.90% | 1.64% | 13.0% |
| 10 | -0.77 | -0.09 | -1.67% | 1.29% | 10.2% |
| 20 | -0.74 | -0.22 | -1.65% | 1.00% | 7.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | -0.13 | -0.04 | -0.08 | 0.03 | -0.22 | -0.19 | -0.18 | -0.22 | -0.23 | -0.49 | -0.31 | -0.14 | -0.32 | -0.28 | -0.16 | -0.08 | -0.19 | -0.24 | -0.33 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | nan | n/a | n/a |
| 2014 | -0.44 | -1.08 | -3.08 |
| 2015 | -0.20 | -0.19 | -2.09 |
| 2016 | 0.16 | 0.76 | -0.34 |
| 2017 | 0.59 | 1.19 | -0.85 |
| 2018 | 0.58 | 2.37 | 0.24 |
| 2019 | 0.75 | 1.89 | 0.67 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.11 | 0.35 |
