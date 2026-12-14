# dx_insider_opportunistic__w42_z

Opportunistic insiders' net open-market purchases (P - S value; owners who traded in each of the 3 previous years but never in one common month) over the last w sessions, over market cap [w=42, z].

Family D, catalogue idea IN2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.42 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 72% |
| event IC (scored names only), mean / t-stat | -0.0026 / -1.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.20 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, best half-life | 0.15 |
| **Sharpe, net of 5 bps/side** | **-0.12** |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.63% |
| long leg / short leg excess return a year | 0.27% / 0.13% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.10 | -0.12 | 0.02 | -0.04 | -0.09 | -0.48 | -0.04 | -0.27 | -0.01 | 0.18 | 0.25 | 0.18 | 0.31 | -0.14 | 0.32 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | 0.07 | -1.30% | 1.25% | 9.9% |
| 2 | -0.32 | 0.07 | -0.87% | 0.81% | 6.5% |
| 5 | -0.29 | 0.05 | -0.77% | 0.65% | 5.2% |
| 10 | -0.22 | 0.08 | -0.59% | 0.54% | 4.3% |
| 20 | -0.12 | 0.15 | -0.31% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.04 | 0.02 | -0.03 | -0.02 | -0.06 | -0.10 | -0.12 | -0.16 | -0.13 | -0.14 | -0.12 | -0.13 | -0.14 | -0.14 | -0.14 | -0.13 | -0.12 | -0.10 | -0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.14 | 1.15 | 0.86 |
| 2013 | 0.03 | -0.74 | -1.07 |
| 2014 | -0.45 | -1.23 | -1.56 |
| 2015 | 0.84 | -1.08 | -1.32 |
| 2016 | -0.40 | 2.16 | 1.91 |
| 2017 | -0.00 | -0.71 | -1.02 |
| 2018 | 0.21 | 0.05 | -0.20 |
| 2019 | 0.09 | 1.02 | 0.78 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.02 | 0.30 |
