# dx_jev_news_drift_short

Short side of NW1: min(0, exponentially decayed Jev news flow with half-life hl), the flow being (P(up) - P(down)) x materiality over articles known at t (confidence >= 0.8, earnings and price-commentary categories dropped) (catalogue section 4, interaction 2) [hl=2, rank].

Family D, catalogue idea NW1x4.2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 3.02 |
| years with positive IC | 88% |
| share of names scored exactly 0 (sparse above 50%) | 52% |
| event IC (scored names only), mean / t-stat | 0.0029 / 2.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.01 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, best half-life | 0.01 |
| **Sharpe, net of 5 bps/side** | **-0.47** |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.64% |
| long leg / short leg excess return a year | 0.07% / -0.06% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.04 | 0.18 | -0.00 | 0.02 | -0.07 | 0.61 | -0.06 | 0.33 | 0.02 | -0.23 | -0.22 | -0.24 | -0.20 | 0.15 | 0.47 | -1.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.64 | 0.39 | -0.84% | 1.09% | 8.7% |
| 2 | -0.65 | 0.13 | -0.86% | 0.77% | 6.1% |
| 5 | -0.58 | 0.07 | -0.79% | 0.64% | 5.1% |
| 10 | -0.51 | 0.05 | -0.72% | 0.54% | 4.3% |
| 20 | -0.47 | 0.01 | -0.69% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.23 | 0.19 | 0.23 | 0.22 | 0.22 | 0.21 | 0.23 | 0.22 | 0.21 | 0.21 | 0.22 | 0.21 | 0.21 | 0.18 | 0.15 | 0.16 | 0.14 | 0.13 | 0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.17 | 0.12 | -0.40 |
| 2013 | 0.17 | -0.84 | -1.36 |
| 2014 | 0.29 | 1.11 | 0.51 |
| 2015 | 0.77 | 1.86 | 1.39 |
| 2016 | -0.12 | -2.01 | -2.43 |
| 2017 | 0.51 | 1.56 | 1.08 |
| 2018 | 0.24 | -0.38 | -0.86 |
| 2019 | 0.13 | -0.68 | -1.09 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.26 | 0.37 |
