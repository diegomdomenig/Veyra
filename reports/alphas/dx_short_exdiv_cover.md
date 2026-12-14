# dx_short_exdiv_cover

Declared dividends: yield x rank of persistent short volume (S1), long the 5 sessions before the ex-date, short the 5 after (used from the session after the declaration) [k=5, rank].

Family D, catalogue idea S14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.12 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0018 / -0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.30 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.80 |
| Sharpe, gross, best half-life | 0.09 |
| **Sharpe, net of 5 bps/side** | **-2.26** |
| Sharpe, net, traded one session later | -1.98 |
| Sharpe, net of the cost model ($100M) | -2.93 |
| annual return, net of 5 bps | -2.96% |
| daily turnover | 22.4% |
| cost-model cost a year | 3.70% |
| long leg / short leg excess return a year | 0.00% / 0.11% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.06 | -0.03 | -0.00 | 0.05 | 0.08 | 0.17 | -0.00 | 0.14 | 0.02 | -0.15 | -0.12 | -0.06 | -0.13 | 0.04 | 0.07 | -2.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.01 | -0.80 | -7.95% | 6.43% | 51.1% |
| 2 | -4.48 | -0.77 | -6.30% | 4.97% | 39.4% |
| 5 | -3.57 | -0.31 | -4.57% | 3.93% | 31.2% |
| 10 | -2.84 | -0.03 | -3.56% | 3.27% | 26.0% |
| 20 | -2.26 | 0.09 | -2.96% | 2.83% | 22.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.10 | -0.06 | -0.08 | -0.04 | 0.26 | 0.23 | 0.16 | 0.27 | 0.40 | 0.48 | 0.28 | 0.14 | 0.21 | 0.07 | -0.05 | 0.03 | 0.08 | 0.22 | 0.24 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.92 | -0.71 | -1.99 |
| 2013 | 0.27 | 0.72 | -1.28 |
| 2014 | 0.33 | -1.23 | -4.25 |
| 2015 | -0.21 | -0.41 | -2.54 |
| 2016 | -0.38 | -1.90 | -4.11 |
| 2017 | -0.27 | 1.54 | -1.50 |
| 2018 | 0.06 | 0.52 | -2.35 |
| 2019 | -0.57 | 2.40 | -0.35 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.03 | -0.01 |
