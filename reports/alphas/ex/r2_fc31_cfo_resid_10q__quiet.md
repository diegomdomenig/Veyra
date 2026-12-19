# r2_fc31_cfo_resid_10q__quiet

The main where fewer than 40 universe names' 10-Qs became usable on the same session as the name's own (quiet days); other names neutral.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.09** |
| Sharpe, gross, unsmoothed | 1.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.06 / 1.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.17 / 1.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 13% / 12% / -0% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 1.15 |
| IC t-stat (Newey-West, 10 lags) | 3.41 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0084 / 4.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.45 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.09 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -4.15 |
| annual return, net of 5 bps | 0.18% |
| daily turnover | 26.0% |
| cost-model cost a year | 18.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.83% / 1.83% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.09 | 0.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.09 | 0.83 |
| residual Sharpe after momentum and reversal | 1.06 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 1.17 | 0.88 |
| rank IC x 100 | 0.15 | 0.15 |
| IC t-stat | 3.41 | 3.39 |
| P&L t-stat, gross, unsmoothed | 3.45 | 2.63 |
| Sharpe, gross, best-net half-life | 1.09 | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | -0.06 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.09 | **1.06** | 0.06 | 0.00 | 0.01 |
| unsmoothed (h0) | 1.09 | 1.06 | 0.06 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.06 | 0.01 | -0.00 | -0.02 | -0.06 | 0.06 | -0.03 | 0.01 | 0.07 | -0.09 | -0.04 | -0.07 | -0.02 | 0.11 | 0.03 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 1.09 | 0.18% | 3.28% | 26.0% |
| 2 | -0.18 | 0.57 | -0.53% | 2.00% | 15.8% |
| 5 | -0.33 | 0.31 | -0.86% | 1.41% | 11.2% |
| 10 | -0.32 | 0.22 | -0.75% | 1.02% | 8.1% |
| 20 | -0.31 | 0.12 | -0.69% | 0.71% | 5.6% |
| 40 | -0.15 | 0.21 | -0.32% | 0.52% | 4.2% |
| 60 | -0.14 | 0.19 | -0.31% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.09 | 0.10 | 0.08 | 0.09 | 0.08 | 0.08 | 0.09 | 0.06 | 0.05 | 0.04 | 0.01 | 0.03 | 0.05 | 0.01 | 0.04 | 0.04 | 0.04 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 0.98 | -0.13 | 0.98 | -0.13 | 0.98 | -0.13 |
| 2013 | 0.07 | 0.18 | -1.24 | 0.18 | -1.24 | 0.18 | -1.24 |
| 2014 | 0.07 | -0.12 | -1.38 | -0.12 | -1.38 | -0.12 | -1.38 |
| 2015 | 0.05 | 1.92 | 0.67 | 1.92 | 0.67 | 1.92 | 0.67 |
| 2016 | 0.35 | 2.26 | 1.23 | 2.26 | 1.23 | 2.26 | 1.23 |
| 2017 | 0.15 | 2.46 | 1.18 | 2.46 | 1.18 | 2.46 | 1.18 |
| 2018 | 0.09 | 1.26 | 0.20 | 1.26 | 0.20 | 1.26 | 0.20 |
| 2019 | 0.25 | 0.58 | -0.57 | 0.58 | -0.57 | 0.58 | -0.57 |
| 2020 | 0.02 | 1.01 | 0.36 | 1.01 | 0.36 | 1.01 | 0.36 |
| 2021 | 0.24 | 0.70 | -0.24 | 0.70 | -0.24 | 0.70 | -0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.09

- Top 1% of name-days: 13% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.17 (return a year 3.83% against 3.70%).
- Against the market: long side 1.83% a year (Sharpe 0.57), short side 1.83% (Sharpe 0.58; positive = its names lagged the market); long share 50%. Raw: long 8.97%, short -5.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 2.38% | 1.08 | 0.25 |
| mid | -7% | -0.27% | -0.13 | 0.28 |
| high | 43% | 1.59% | 0.73 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ISRG@2004-01-02 | ISRG | -0.187% | -5.1% | 693 |
| PNR@2004-01-02 | PNR | 0.167% | 4.5% | 417 |
| KMRT@2004-01-02 | SHLD | 0.161% | 4.4% | 453 |
| HAL@2004-01-02 | HAL | -0.157% | -4.2% | 219 |
| CE@2005-01-21 | CE | -0.157% | -4.2% | 618 |
| PCTY@2014-03-19 | PCTY | 0.152% | 4.1% | 100 |
| SFIX@2017-11-17 | SFIX | 0.142% | 3.8% | 168 |
| PLCE@2004-01-02 | PLCE | -0.137% | -3.7% | 778 |
| DDS@2004-01-02 | DDS | 0.132% | 3.6% | 791 |
| CIR@2004-01-02 | CIR | -0.130% | -3.5% | 157 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-21 | KMRT@2004-01-02 | SHLD | 0.16387 | 7.2% | 1.1734% | 3.2% |  |
| 2020-06-01 | MYOV@2016-10-27 | MYOV | 0.02779 | 38.2% | 1.0617% | 2.9% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.02255 | 45.4% | -1.0234% | -2.8% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.01893 | 46.8% | -0.8867% | -2.4% |  |
| 2019-05-21 | CIR@2004-01-02 | CIR | -0.02135 | 40.2% | -0.8595% | -2.3% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.01676 | 51.3% | 0.8594% | 2.3% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.01362 | -61.9% | -0.8438% | -2.3% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00973 | 81.1% | -0.7890% | -2.1% |  |
| 2018-05-01 | PNR@2004-01-02 | PNR | -0.02289 | -33.4% | 0.7641% | 2.1% |  |
| 2020-03-16 | AXSM@2015-11-19 | AXSM | 0.02550 | -29.9% | -0.7620% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.02 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **74,279**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
