# r2_pr17_predicted_jump_premium__annual_half_s

__annual in the less liquid half only.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.84 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.79 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 162% / 18% / 31% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.82 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.70 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.88 |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -1.45 |
| annual return, net of 5 bps | -0.87% |
| daily turnover | 5.5% |
| cost-model cost a year | 2.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / -0.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.89 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.87 | 0.89 |
| residual Sharpe after momentum and reversal | 0.84 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.80 |
| rank IC x 100 | 0.11 | 0.16 |
| IC t-stat | 0.82 | 1.21 |
| P&L t-stat, gross, unsmoothed | 2.70 | 2.70 |
| Sharpe, gross, best-net half-life | 0.04 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 | -0.44 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **0.84** | -0.00 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.87 | 0.84 | -0.00 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.06 | -0.06 | -0.00 | 0.02 | 0.09 | -0.07 | -0.09 | -0.19 | 0.06 | 0.03 | 0.05 | 0.14 | 0.05 | -0.06 | 0.08 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.88 | 0.87 | -1.92% | 3.58% | 28.4% |
| 2 | -0.55 | 0.73 | -1.13% | 2.39% | 19.0% |
| 5 | -0.73 | 0.36 | -1.39% | 1.82% | 14.4% |
| 10 | -0.90 | 0.03 | -1.62% | 1.41% | 11.2% |
| 20 | -0.87 | -0.12 | -1.54% | 1.08% | 8.6% |
| 40 | -0.64 | -0.06 | -1.17% | 0.82% | 6.5% |
| 60 | -0.47 | 0.04 | -0.87% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.10 | 0.15 | 0.11 | 0.06 | 0.10 | 0.01 | -0.00 | -0.03 | -0.02 | -0.07 | -0.04 | -0.04 | -0.07 | -0.00 | -0.00 | 0.04 | -0.03 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 1.53 | -0.46 | 1.53 | -0.46 | -0.62 | -1.21 |
| 2013 | -0.73 | -0.50 | -2.83 | -0.50 | -2.83 | -0.24 | -0.92 |
| 2014 | 0.41 | 1.80 | 0.10 | 1.80 | 0.10 | -0.13 | -0.69 |
| 2015 | -0.04 | 0.74 | -1.12 | 0.74 | -1.12 | -0.33 | -0.85 |
| 2016 | -0.74 | 1.72 | -0.19 | 1.72 | -0.19 | 1.88 | 1.41 |
| 2017 | 0.45 | 1.29 | -0.62 | 1.29 | -0.62 | -0.62 | -1.15 |
| 2018 | 0.04 | 0.59 | -1.16 | 0.59 | -1.16 | 0.24 | -0.33 |
| 2019 | 0.82 | -0.03 | -1.94 | -0.03 | -1.94 | -1.05 | -1.62 |
| 2020 | 0.76 | 2.14 | 0.85 | 2.14 | 0.85 | -0.61 | -0.96 |
| 2021 | 0.05 | -1.02 | -2.63 | -1.02 | -2.63 | 1.70 | 1.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: 162% of the gross P&L (18% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.59% against 1.90%).
- Against the market: long side 1.62% a year (Sharpe 0.59), short side 0.27% (Sharpe 0.13; positive = its names lagged the market); long share 86%. Raw: long 9.48%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 1.38% | 0.71 | 0.63 |
| mid | 27% | 0.52% | 0.36 | 0.37 |
| high | 0% | 0.00% | 0.07 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MOV@2004-01-02 | MOV | 0.135% | 7.1% | 2517 |
| IDIX@2004-07-22 | IDIX | 0.132% | 6.9% | 201 |
| AIMT@2015-08-06 | AIMT | 0.096% | 5.1% | 638 |
| HTI@2004-11-01 | HALO | 0.083% | 4.4% | 2126 |
| ATU@2004-01-02 | EPAC | -0.082% | -4.3% | 2503 |
| PRTA@2012-12-21 | PRTA | 0.081% | 4.3% | 1746 |
| SPWRA@2008-09-30 | SPWR | 0.076% | 4.0% | 824 |
| AMBA@2012-10-10 | AMBA | 0.075% | 3.9% | 452 |
| VSAT@2004-01-02 | VSAT | 0.074% | 3.9% | 2201 |
| LCI@2004-01-02 | LCI | -0.072% | -3.8% | 1032 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00558 | 229.0% | 1.2791% | 6.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00556 | 171.6% | 0.9537% | 5.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00645 | 146.0% | 0.9412% | 4.9% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00597 | 92.4% | 0.5519% | 2.9% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00688 | 78.7% | 0.5413% | 2.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00442 | 121.7% | 0.5372% | 2.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00228 | 230.9% | 0.5255% | 2.8% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00532 | -82.8% | -0.4409% | -2.3% | yes |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00570 | -75.9% | -0.4323% | -2.3% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | 0.00857 | 47.2% | 0.4046% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.14 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **3,768**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
