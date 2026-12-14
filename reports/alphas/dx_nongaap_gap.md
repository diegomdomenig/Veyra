# dx_nongaap_gap

Minus the street-minus-GAAP EPS gap (Benzinga actual vs SEC quarterly EPS, over the close before the release), mean of the last q releases, known at the later of the release and the 10-Q/10-K; held to the next release (max 126 sessions) [q=4, rank].

Family D, catalogue idea EA13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.13 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, best half-life | 0.40 |
| **Sharpe, net of 5 bps/side** | **-0.01** |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.56% |
| long leg / short leg excess return a year | 0.23% / 0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.02 | 0.06 | 0.00 | 0.00 | -0.10 | 0.23 | 0.04 | 0.22 | 0.09 | -0.02 | -0.13 | -0.01 | -0.18 | 0.11 | 0.15 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 0.40 | -0.02% | 0.37% | 2.9% |
| 2 | -0.02 | 0.35 | -0.04% | 0.31% | 2.4% |
| 5 | -0.05 | 0.30 | -0.08% | 0.29% | 2.3% |
| 10 | -0.07 | 0.27 | -0.11% | 0.27% | 2.2% |
| 20 | -0.09 | 0.25 | -0.14% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.10 | 0.10 | 0.10 | 0.09 | 0.10 | 0.11 | 0.11 | 0.11 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.09 | 0.12 | 0.11 | 0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.06 | 1.16 | 0.73 |
| 2013 | -0.10 | -0.60 | -1.08 |
| 2014 | -0.40 | -1.65 | -2.14 |
| 2015 | 0.43 | 1.09 | 0.64 |
| 2016 | 0.14 | 0.08 | -0.30 |
| 2017 | 0.36 | 1.17 | 0.79 |
| 2018 | 0.23 | 0.87 | 0.40 |
| 2019 | 0.18 | 0.48 | 0.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.02 | 0.16 |
