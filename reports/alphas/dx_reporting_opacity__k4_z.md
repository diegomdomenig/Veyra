# dx_reporting_opacity__k4_z

Minus the average cross-sectional rank of reporting complexity (log distinct standard XBRL tags in the filing) and of the first-digit (Benford) deviation of its USD values (over its expected size), each averaged over the firm's last k 10-K/10-Q filings and known from acceptance (custom-tag share not available on disk) [k=4, z].

Family D, catalogue idea FB6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.74 |
| IC t-stat (Newey-West, 10 lags) | 2.15 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, best half-life | 0.26 |
| **Sharpe, net of 5 bps/side** | **-0.11** |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.34% |
| long leg / short leg excess return a year | 0.41% / -0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.05 | 0.21 | -0.08 | 0.02 | 0.06 | 0.37 | 0.06 | 0.28 | -0.05 | -0.18 | -0.33 | -0.24 | -0.44 | 0.15 | 0.35 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.25 | -0.23% | 0.33% | 2.6% |
| 2 | -0.11 | 0.27 | -0.15% | 0.27% | 2.2% |
| 5 | -0.11 | 0.26 | -0.15% | 0.26% | 2.0% |
| 10 | -0.13 | 0.23 | -0.17% | 0.24% | 1.9% |
| 20 | -0.15 | 0.21 | -0.20% | 0.23% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.17 | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 | 0.15 | 0.15 | 0.14 | 0.14 | 0.15 | 0.15 | 0.15 | 0.14 | 0.14 | 0.13 | 0.13 | 0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.14 | -0.05 | -0.45 |
| 2013 | 0.14 | 0.09 | -0.34 |
| 2014 | 0.09 | 0.09 | -0.32 |
| 2015 | 0.40 | 1.42 | 1.07 |
| 2016 | -0.39 | -1.18 | -1.52 |
| 2017 | 0.32 | 0.46 | 0.08 |
| 2018 | 0.35 | 1.02 | 0.61 |
| 2019 | 0.30 | 0.32 | 0.02 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.14 | 0.12 |
