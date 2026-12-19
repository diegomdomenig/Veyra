# r2_fc34_tenq_news_composite__cfo_h5

__cfo (the cash-flow component alone) at DECAY 5; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.04** |
| Sharpe, gross, unsmoothed | 2.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.04 / 2.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.12 / 2.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 22% / 19% |
| rank IC (1 session ahead), mean | 0.0058 |
| IC information ratio, annualised | 4.29 |
| IC t-stat (Newey-West, 10 lags) | 7.21 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0252 / 8.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 6.54 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 2.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.64 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -5.65 |
| annual return, net of 5 bps | 1.89% |
| daily turnover | 32.4% |
| cost-model cost a year | 27.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.68% / 2.39% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 40% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.04 | 1.80 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.04 | 1.80 |
| residual Sharpe after momentum and reversal | 2.04 | 1.86 |
| Sharpe, gross, returns clipped at ±30% | 2.12 | 1.92 |
| rank IC x 100 | 0.58 | 0.61 |
| IC t-stat | 7.21 | 7.71 |
| P&L t-stat, gross, unsmoothed | 6.54 | 5.58 |
| Sharpe, gross, best-net half-life | 2.04 | 1.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 | 0.47 |
| best-net half-life | 0 | 0 |
| style R² | 0.05 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.04 | **2.04** | 0.03 | -0.02 | 0.00 |
| unsmoothed (h0) | 2.04 | 2.04 | 0.03 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.14 | 0.03 | 0.00 | -0.02 | -0.03 | 0.02 | 0.01 | -0.05 | 0.10 | -0.02 | -0.06 | -0.03 | -0.06 | 0.07 | 0.05 | 0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.64 | 2.04 | 1.89% | 4.08% | 32.4% |
| 2 | 0.27 | 1.41 | 0.64% | 2.52% | 20.0% |
| 5 | -0.22 | 0.99 | -0.34% | 1.70% | 13.5% |
| 10 | -0.38 | 0.77 | -0.53% | 1.39% | 11.1% |
| 20 | 0.09 | 0.73 | 0.12% | 0.63% | 5.0% |
| 40 | 0.13 | 0.60 | 0.19% | 0.45% | 3.6% |
| 60 | 0.15 | 0.59 | 0.23% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.58 | 0.38 | 0.33 | 0.23 | 0.15 | 0.15 | 0.17 | 0.12 | 0.09 | 0.14 | 0.14 | 0.12 | 0.12 | 0.08 | 0.03 | -0.01 | 0.06 | 0.09 | -0.01 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 1.58 | -0.43 | 1.58 | -0.43 | 1.58 | -0.43 |
| 2013 | 0.66 | 2.57 | 0.13 | 2.57 | 0.13 | 2.57 | 0.13 |
| 2014 | 0.39 | 2.31 | 0.04 | 2.31 | 0.04 | 2.31 | 0.04 |
| 2015 | 0.59 | 3.17 | 1.39 | 3.17 | 1.39 | 3.17 | 1.39 |
| 2016 | 0.68 | 3.31 | 1.63 | 3.31 | 1.63 | 3.31 | 1.63 |
| 2017 | 1.38 | 4.21 | 2.25 | 4.21 | 2.25 | 4.21 | 2.25 |
| 2018 | 0.91 | 2.79 | 1.40 | 2.79 | 1.40 | 2.79 | 1.40 |
| 2019 | 0.32 | 1.26 | -0.81 | 1.26 | -0.81 | 1.26 | -0.81 |
| 2020 | 0.44 | 1.39 | 0.66 | 1.39 | 0.66 | 1.39 | 0.66 |
| 2021 | 0.01 | 1.45 | 0.09 | 1.45 | 0.09 | 1.45 | 0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.04

- Top 1% of name-days: 36% of the gross P&L (22% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 2.12 (return a year 6.13% against 6.07%).
- Against the market: long side 3.68% a year (Sharpe 1.65), short side 2.39% (Sharpe 1.04; positive = its names lagged the market); long share 61%. Raw: long 3.88%, short 2.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 3.44% | 1.95 | 0.12 |
| mid | 26% | 1.56% | 0.85 | 0.12 |
| high | 18% | 1.07% | 0.76 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLXN@2014-02-12 |  | 0.345% | 5.7% | 51 |
| CTRN@2005-05-18 | CTRN | 0.206% | 3.4% | 73 |
| CMTL@2004-01-02 | CMTL | 0.193% | 3.2% | 102 |
| DDS@2004-01-02 | DDS | 0.176% | 2.9% | 97 |
| FRAN@2011-07-22 | FRAN | -0.174% | -2.9% | 53 |
| CMN@2004-01-02 |  | -0.174% | -2.9% | 68 |
| JWN@2004-01-02 | JWN | 0.167% | 2.8% | 98 |
| BNFT@2013-09-18 | BNFT | 0.144% | 2.4% | 113 |
| TRMR@2013-06-27 | TLRA | 0.141% | 2.3% | 6 |
| DOMO@2018-06-29 | DOMO | 0.138% | 2.3% | 11 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | FLXN@2014-02-12 | FLXN | -0.08519 | -32.2% | 2.7464% | 4.5% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.03264 | 46.8% | -1.5285% | -2.5% |  |
| 2020-03-18 | TRMR@2013-06-27 | TLRA | -0.06795 | -20.7% | 1.4058% | 2.3% |  |
| 2020-03-18 | TROX@2012-06-18 | TROX | 0.06499 | -19.2% | -1.2493% | -2.1% |  |
| 2018-03-20 | ARNA@2004-01-02 | ARNA | 0.03981 | 28.7% | 1.1418% | 1.9% |  |
| 2020-03-18 | FLXN@2014-02-12 | FLXN | -0.05162 | -21.8% | 1.1257% | 1.9% |  |
| 2020-03-16 | AKBA@2014-03-20 | AKBA | 0.07767 | -14.5% | -1.1228% | -1.9% |  |
| 2020-03-16 | REGI@2012-01-19 | REGI | -0.04029 | -26.6% | 1.0714% | 1.8% |  |
| 2020-03-13 | CCRN@2004-01-02 | CCRN | -0.04657 | 22.7% | -1.0574% | -1.7% |  |
| 2020-03-18 | SLS@2004-01-02 | IIN | -0.06317 | -15.5% | 0.9787% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.01 | 0.38 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **83,491**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
