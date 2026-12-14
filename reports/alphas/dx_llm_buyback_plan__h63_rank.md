# dx_llm_buyback_plan__h63_rank

Stated buyback plans (MD&A, LLM read -2..2): long new or larger programmes, short suspensions, held h sessions or until the next filing states a plan [h=63, rank].

Family D, catalogue idea CA2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0060 |
| IC information ratio, annualised | -1.49 |
| IC t-stat (Newey-West, 10 lags) | -4.45 |
| years with positive IC | 12% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.54 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, best half-life | 0.06 |
| **Sharpe, net of 5 bps/side** | **-0.33** |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year | 0.96% / -0.90% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.02 | -0.15 | 0.09 | -0.03 | -0.08 | -0.02 | 0.04 | 0.01 | 0.03 | 0.02 | 0.01 | 0.18 | 0.05 | -0.03 | 0.07 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | 0.18 | -0.73% | 0.77% | 6.1% |
| 2 | -0.41 | 0.10 | -0.64% | 0.55% | 4.4% |
| 5 | -0.40 | 0.06 | -0.62% | 0.46% | 3.7% |
| 10 | -0.37 | 0.04 | -0.59% | 0.41% | 3.2% |
| 20 | -0.33 | 0.06 | -0.52% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.60 | -0.60 | -0.57 | -0.60 | -0.58 | -0.54 | -0.57 | -0.62 | -0.62 | -0.61 | -0.66 | -0.64 | -0.66 | -0.64 | -0.65 | -0.60 | -0.68 | -0.65 | -0.68 | -0.72 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.40 | 0.30 | -0.06 |
| 2013 | -0.79 | -0.91 | -1.37 |
| 2014 | -0.76 | 0.27 | -0.24 |
| 2015 | -1.31 | 0.34 | -0.03 |
| 2016 | 0.07 | -0.54 | -0.90 |
| 2017 | -0.54 | 1.32 | 0.90 |
| 2018 | -0.80 | -0.88 | -1.27 |
| 2019 | -0.29 | 0.51 | 0.13 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.71 | -0.64 | -0.45 |
