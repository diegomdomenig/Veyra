# dx_payout_funding_gap__l252_z

Payout funding gap: minus (TTM dividends + repurchases - (CFO - capex)) / market cap when the gap is positive now and l sessions ago and long-term debt rose over the year; 0 else [l=252, z].

Family D, catalogue idea CA13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0028 |
| IC information ratio, annualised | -0.59 |
| IC t-stat (Newey-West, 10 lags) | -1.85 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | 0.0115 / 3.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.07 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, best half-life | 0.03 |
| **Sharpe, net of 5 bps/side** | **-0.19** |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | -0.49% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.49% |
| long leg / short leg excess return a year | -0.20% / 0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.13 | 0.00 | 0.04 | 0.07 | -0.05 | 0.26 | 0.04 | 0.21 | -0.01 | -0.17 | -0.24 | 0.10 | -0.28 | 0.04 | 0.20 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | -0.02 | -0.87% | 0.56% | 4.4% |
| 2 | -0.27 | -0.03 | -0.72% | 0.40% | 3.2% |
| 5 | -0.29 | -0.06 | -0.75% | 0.35% | 2.8% |
| 10 | -0.26 | -0.04 | -0.68% | 0.33% | 2.6% |
| 20 | -0.19 | 0.03 | -0.49% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.28 | -0.27 | -0.30 | -0.31 | -0.29 | -0.30 | -0.31 | -0.32 | -0.35 | -0.35 | -0.34 | -0.33 | -0.29 | -0.31 | -0.32 | -0.32 | -0.31 | -0.30 | -0.32 | -0.31 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.54 | 1.25 | 1.01 |
| 2013 | -0.09 | -0.36 | -0.61 |
| 2014 | -0.23 | 1.45 | 1.21 |
| 2015 | -0.47 | 2.16 | 1.96 |
| 2016 | -0.13 | -1.11 | -1.29 |
| 2017 | -0.34 | -1.16 | -1.41 |
| 2018 | -0.12 | -1.15 | -1.39 |
| 2019 | -0.32 | -0.89 | -1.10 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.47 | -0.16 |
