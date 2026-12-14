# dx_reporting_opacity__k2_rank

Minus the average cross-sectional rank of reporting complexity (log distinct standard XBRL tags in the filing) and of the first-digit (Benford) deviation of its USD values (over its expected size), each averaged over the firm's last k 10-K/10-Q filings and known from acceptance (custom-tag share not available on disk) [k=2, rank].

Family D, catalogue idea FB6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 0.89 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, best half-life | 0.39 |
| **Sharpe, net of 5 bps/side** | **-0.01** |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.36% |
| long leg / short leg excess return a year | 0.46% / 0.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.04 | 0.19 | -0.09 | 0.01 | 0.05 | 0.32 | 0.07 | 0.25 | -0.05 | -0.14 | -0.31 | -0.24 | -0.42 | 0.13 | 0.31 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | 0.19 | -0.50% | 0.50% | 4.0% |
| 2 | -0.19 | 0.29 | -0.25% | 0.39% | 3.1% |
| 5 | -0.11 | 0.35 | -0.14% | 0.34% | 2.7% |
| 10 | -0.05 | 0.37 | -0.07% | 0.31% | 2.5% |
| 20 | -0.01 | 0.39 | -0.02% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.09 | 0.09 | 0.10 | 0.11 | 0.11 | 0.11 | 0.11 | 0.12 | 0.11 | 0.12 | 0.12 | 0.13 | 0.13 | 0.13 | 0.13 | 0.12 | 0.13 | 0.13 | 0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.09 | 0.16 | -0.29 |
| 2013 | 0.09 | -0.19 | -0.67 |
| 2014 | -0.12 | 0.48 | 0.05 |
| 2015 | 0.32 | 1.60 | 1.20 |
| 2016 | -0.46 | -0.88 | -1.24 |
| 2017 | 0.15 | 0.34 | -0.06 |
| 2018 | 0.39 | 1.15 | 0.70 |
| 2019 | 0.09 | 0.53 | 0.20 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.11 | 0.03 |
