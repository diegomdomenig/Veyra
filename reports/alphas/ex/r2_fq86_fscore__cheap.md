# r2_fq86_fscore__cheap

The F-score in the cheapest third by intangible-adjusted book / market cap (FQ46a) only (variant b, the paper's setting).

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.15** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.02 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.26 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -434% / 11% / 58% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.50 |
| IC t-stat (Newey-West, 10 lags) | 4.67 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0049 / 4.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.49 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -1.71 |
| annual return, net of 5 bps | -0.81% |
| daily turnover | 7.5% |
| cost-model cost a year | 4.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / 0.29% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.15 | 0.02 |
| residual Sharpe after momentum and reversal | -0.02 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.15 |
| rank IC x 100 | 0.27 | 0.29 |
| IC t-stat | 4.67 | 4.15 |
| P&L t-stat, gross, unsmoothed | 0.49 | 0.07 |
| Sharpe, gross, best-net half-life | 0.15 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.33 |
| best-net half-life | 0 | 0 |
| style R² | 0.33 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.15 | **-0.02** | 0.15 | 0.06 | 0.08 |
| unsmoothed (h0) | 0.15 | -0.02 | 0.15 | 0.06 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.10 | -0.21 | -0.03 | 0.05 | -0.14 | 0.23 | -0.10 | 0.05 | 0.18 | 0.02 | 0.02 | 0.39 | 0.03 | 0.03 | 0.33 | -0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.15 | -0.81% | 0.94% | 7.5% |
| 2 | -0.32 | 0.01 | -0.81% | 0.59% | 4.7% |
| 5 | -0.35 | -0.05 | -0.85% | 0.49% | 3.9% |
| 10 | -0.36 | -0.08 | -0.89% | 0.43% | 3.4% |
| 20 | -0.38 | -0.11 | -0.91% | 0.39% | 3.1% |
| 40 | -0.38 | -0.13 | -0.91% | 0.36% | 2.8% |
| 60 | -0.37 | -0.12 | -0.88% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.24 | 0.22 | 0.22 | 0.21 | 0.24 | 0.22 | 0.23 | 0.22 | 0.22 | 0.21 | 0.20 | 0.19 | 0.17 | 0.19 | 0.19 | 0.18 | 0.16 | 0.18 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | -0.66 | -1.35 | -0.66 | -1.35 | -0.66 | -1.35 |
| 2013 | 0.23 | 0.38 | -0.27 | 0.38 | -0.27 | 0.38 | -0.27 |
| 2014 | 0.61 | 2.25 | 1.63 | 2.25 | 1.63 | 2.25 | 1.63 |
| 2015 | 0.49 | 1.12 | 0.63 | 1.12 | 0.63 | 1.12 | 0.63 |
| 2016 | 0.19 | -0.47 | -0.95 | -0.47 | -0.95 | -0.47 | -0.95 |
| 2017 | 0.38 | 0.15 | -0.35 | 0.15 | -0.35 | 0.15 | -0.35 |
| 2018 | -0.01 | -0.42 | -0.90 | -0.42 | -0.90 | -0.42 | -0.90 |
| 2019 | -0.18 | -1.61 | -2.15 | -1.61 | -2.15 | -1.61 | -2.15 |
| 2020 | -0.06 | -1.14 | -1.48 | -1.14 | -1.48 | -1.14 | -1.48 |
| 2021 | 0.70 | 2.41 | 2.05 | 2.41 | 2.05 | 2.41 | 2.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.15

- Top 1% of name-days: -434% of the gross P&L (11% of the absolute contributions); top 10 names: 58%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.64% against 0.38%).
- Against the market: long side 0.09% a year (Sharpe 0.03), short side 0.29% (Sharpe 0.09; positive = its names lagged the market); long share 24%. Raw: long 7.98%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 114% | 0.44% | 0.23 | 0.46 |
| mid | -21% | -0.08% | -0.05 | 0.29 |
| high | 7% | 0.03% | 0.02 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LE@2014-04-07 | LE | 0.130% | 34.2% | 1689 |
| TROX@2012-06-18 | TROX | 0.103% | 27.0% | 1473 |
| X@2004-01-02 | X | -0.093% | -24.3% | 2513 |
| ANF@2004-01-02 | ANF | -0.092% | -24.0% | 2275 |
| BWS@2004-01-02 | CAL | 0.089% | 23.4% | 2457 |
| CONN@2004-01-02 | CONN | -0.089% | -23.4% | 1679 |
| UTHR@2004-01-02 | UTHR | 0.087% | 22.8% | 2033 |
| REGI@2012-01-19 | REGI | 0.084% | 22.0% | 2092 |
| SYNA@2004-01-02 | SYNA | 0.083% | 21.8% | 1943 |
| LCI@2004-01-02 | LCI | -0.083% | -21.8% | 1011 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00403 | 171.6% | -0.6917% | -18.1% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00478 | 91.1% | 0.4356% | 11.4% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00453 | 81.1% | -0.3673% | -9.6% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00370 | 92.8% | -0.3437% | -9.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00265 | 119.6% | -0.3170% | -8.3% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00478 | 66.2% | 0.3163% | 8.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00242 | 130.0% | -0.3147% | -8.3% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00372 | 80.4% | -0.2990% | -7.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00336 | 87.7% | -0.2949% | -7.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00237 | 121.7% | -0.2878% | -7.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.38 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **82,546**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
