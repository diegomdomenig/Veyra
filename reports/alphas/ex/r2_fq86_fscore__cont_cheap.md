# r2_fq86_fscore__cont_cheap

__cont in the cheapest third by IBE / market cap only.

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.20** |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.37 / -0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.11 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 335% / 12% / -11% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 3.02 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 3.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.62 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.63 |
| Sharpe, net, traded one session later | -0.83 |
| Sharpe, net of the cost model ($100M) | -1.97 |
| annual return, net of 5 bps | -1.71% |
| daily turnover | 7.4% |
| cost-model cost a year | 4.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.25% / -0.27% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.20 | -0.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.20 | -0.24 |
| residual Sharpe after momentum and reversal | -0.37 | -0.25 |
| Sharpe, gross, returns clipped at ±30% | -0.11 | -0.14 |
| rank IC x 100 | 0.18 | 0.20 |
| IC t-stat | 3.02 | 3.19 |
| P&L t-stat, gross, unsmoothed | -0.62 | -0.73 |
| Sharpe, gross, best-net half-life | -0.20 | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 | -0.60 |
| best-net half-life | 0 | 0 |
| style R² | 0.30 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.20 | **-0.37** | 0.17 | 0.05 | 0.08 |
| unsmoothed (h0) | -0.20 | -0.37 | 0.17 | 0.05 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | -0.15 | -0.00 | 0.01 | -0.03 | 0.25 | -0.07 | 0.03 | 0.15 | -0.00 | -0.03 | 0.36 | -0.01 | 0.09 | 0.30 | -1.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | -0.20 | -1.71% | 0.93% | 7.4% |
| 2 | -0.66 | -0.36 | -1.76% | 0.57% | 4.5% |
| 5 | -0.68 | -0.41 | -1.79% | 0.47% | 3.7% |
| 10 | -0.70 | -0.45 | -1.82% | 0.42% | 3.3% |
| 20 | -0.73 | -0.49 | -1.86% | 0.38% | 3.0% |
| 40 | -0.75 | -0.51 | -1.86% | 0.34% | 2.7% |
| 60 | -0.75 | -0.51 | -1.82% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.16 | 0.15 | 0.14 | 0.15 | 0.14 | 0.12 | 0.10 | 0.10 | 0.11 | 0.09 | 0.09 | 0.08 | 0.06 | 0.07 | 0.07 | 0.06 | 0.06 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | -1.49 | -2.10 | -1.49 | -2.10 | -1.49 | -2.10 |
| 2013 | 0.40 | 0.78 | 0.17 | 0.78 | 0.17 | 0.78 | 0.17 |
| 2014 | 0.44 | 2.10 | 1.55 | 2.10 | 1.55 | 2.10 | 1.55 |
| 2015 | 0.34 | 1.22 | 0.77 | 1.22 | 0.77 | 1.22 | 0.77 |
| 2016 | 0.10 | -1.08 | -1.53 | -1.08 | -1.53 | -1.08 | -1.53 |
| 2017 | 0.35 | -0.05 | -0.48 | -0.05 | -0.48 | -0.05 | -0.48 |
| 2018 | -0.08 | -0.65 | -1.09 | -0.65 | -1.09 | -0.65 | -1.09 |
| 2019 | -0.45 | -2.02 | -2.48 | -2.02 | -2.48 | -2.02 | -2.48 |
| 2020 | -0.28 | -1.91 | -2.26 | -1.91 | -2.26 | -1.91 | -2.26 |
| 2021 | 0.67 | 1.84 | 1.50 | 1.84 | 1.50 | 1.84 | 1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.20

- Top 1% of name-days: 335% of the gross P&L (12% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.28% against -0.53%).
- Against the market: long side -0.25% a year (Sharpe -0.08), short side -0.27% (Sharpe -0.08; positive = its names lagged the market); long share 48%. Raw: long 7.63%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | -0.36% | -0.19 | 0.47 |
| mid | -10% | 0.05% | 0.04 | 0.29 |
| high | 42% | -0.22% | -0.21 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| X@2004-01-02 | X | -0.141% | 26.6% | 2513 |
| SYNA@2004-01-02 | SYNA | 0.125% | -23.6% | 1943 |
| REGI@2012-01-19 | REGI | 0.114% | -21.5% | 2092 |
| FPRX@2013-09-18 | FPRX | 0.113% | -21.3% | 883 |
| UTHR@2004-01-02 | UTHR | 0.091% | -17.2% | 2033 |
| FOSL@2004-01-02 | FOSL | -0.087% | 16.5% | 1236 |
| TROX@2012-06-18 | TROX | 0.085% | -16.1% | 1473 |
| ABFS@2004-01-02 | ARCB | -0.083% | 15.7% | 2312 |
| TUP@2004-01-02 | TUP | -0.080% | 15.1% | 954 |
| RAIL@2005-04-06 | RAIL | -0.078% | 14.7% | 1468 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00426 | 171.6% | -0.7307% | 13.8% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00564 | 91.1% | 0.5140% | -9.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00345 | 121.7% | -0.4191% | 7.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00233 | 172.2% | -0.4006% | 7.6% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00490 | 81.1% | -0.3974% | 7.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00330 | 119.6% | -0.3945% | 7.5% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00562 | 66.2% | 0.3720% | -7.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00152 | 230.9% | -0.3510% | 6.6% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00435 | 80.4% | -0.3494% | 6.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00179 | 193.5% | -0.3460% | 6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.22 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **82,798**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
