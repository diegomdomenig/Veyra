# r2_fl49_shelf_runup_hazard__gated

FL49 shelf run-up hazard: minus Open x max(U, 0); Open = the firm's latest non-automatic shelf (S-3, F-3, known by 15:30) known in the last 252 sessions with no offering prospectus (424B2/4/5, no note programmes) known since; U = z over the universe of the industry-adjusted log return over the 63 sessions to t-1; others 0, sessions with no live name NaN; ranked only among names with an open shelf (others neutral).

Family FL, catalogue idea FL49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.05 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.26 / -0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -528% / 28% / -162% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.72 |
| IC t-stat (Newey-West, 10 lags) | -2.19 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 52% |
| event IC (scored names only), mean / t-stat | -0.0069 / -1.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.31 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -2.05% |
| daily turnover | 7.8% |
| cost-model cost a year | 9.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -3.11% / 2.27% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | 0.18 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | -0.10 | 0.18 |
| residual Sharpe after momentum and reversal | -0.05 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | -0.26 | 0.18 |
| rank IC x 100 | -0.11 | -0.10 |
| IC t-stat | -2.19 | -1.94 |
| P&L t-stat, gross, unsmoothed | -0.31 | 0.54 |
| Sharpe, gross, best-net half-life | -0.06 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.00 |
| best-net half-life | 10 | 5 |
| style R² | 0.04 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.06 | **-0.05** | -0.45 | 0.23 | 0.03 |
| unsmoothed (h0) | -0.10 | -0.12 | -0.43 | 0.34 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.05 | 0.00 | -0.02 | -0.00 | 0.03 | -0.15 | -0.05 | -0.03 | -0.13 | 0.02 | 0.04 | 0.01 | 0.04 | -0.01 | 0.04 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | -0.10 | -5.06% | 3.37% | 26.8% |
| 2 | -0.24 | -0.10 | -3.32% | 1.62% | 12.9% |
| 5 | -0.17 | -0.06 | -2.22% | 1.20% | 9.5% |
| 10 | -0.16 | -0.06 | -2.05% | 0.98% | 7.8% |
| 20 | -0.23 | -0.14 | -2.72% | 0.82% | 6.5% |
| 40 | -0.36 | -0.27 | -3.80% | 0.70% | 5.5% |
| 60 | -0.39 | -0.30 | -3.91% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.11 | -0.13 | -0.12 | -0.08 | -0.10 | -0.10 | -0.12 | -0.12 | -0.10 | -0.15 | -0.16 | -0.11 | -0.14 | -0.16 | -0.12 | -0.12 | -0.10 | -0.11 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | -2.04 | -2.21 | -1.90 | -2.33 | -2.10 | -2.25 |
| 2013 | -0.04 | -1.03 | -1.23 | -0.35 | -0.83 | -1.49 | -1.67 |
| 2014 | -0.05 | 0.45 | 0.40 | 0.38 | 0.24 | 0.49 | 0.43 |
| 2015 | -0.16 | 1.17 | 1.02 | 0.95 | 0.59 | 0.72 | 0.58 |
| 2016 | -0.31 | -1.61 | -1.74 | -1.49 | -1.78 | -1.84 | -1.97 |
| 2017 | 0.03 | 0.87 | 0.71 | -0.20 | -0.56 | 1.03 | 0.88 |
| 2018 | -0.21 | -0.28 | -0.39 | 0.30 | 0.01 | -0.16 | -0.26 |
| 2019 | -0.38 | -0.04 | -0.12 | -1.27 | -1.44 | 0.50 | 0.43 |
| 2020 | 0.30 | 0.87 | 0.75 | 1.50 | 1.21 | 0.80 | 0.70 |
| 2021 | -0.13 | -0.51 | -0.63 | 0.20 | -0.12 | -0.69 | -0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.06

- Top 1% of name-days: -528% of the gross P&L (28% of the absolute contributions); top 10 names: -162%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -2.70% against -0.78%).
- Against the market: long side -2.95% a year (Sharpe -0.25), short side 2.18% (Sharpe 0.22; positive = its names lagged the market); long share 382%. Raw: long 4.93%, short -5.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 116% | -0.90% | -0.09 | 0.67 |
| mid | 62% | -0.48% | -0.05 | 0.23 |
| high | -78% | 0.61% | 0.19 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 1.891% | -243.3% | 1024 |
| RLYP@2013-11-15 |  | 0.737% | -94.9% | 228 |
| CLVS@2011-11-16 | CLVS | -0.710% | 91.4% | 1171 |
| MRTX@2013-07-15 | MRTX | -0.642% | 82.6% | 103 |
| DERM@2014-10-03 |  | 0.616% | -79.3% | 327 |
| AFFY@2006-12-15 | AFFY | -0.585% | 75.3% | 290 |
| DEPO@2004-01-02 | ASRT | 0.576% | -74.0% | 169 |
| GPRE@2006-03-15 | GPRE | -0.562% | 72.2% | 1055 |
| BLCM@2014-12-18 | BLCM | -0.558% | 71.7% | 672 |
| EGY@2004-07-21 | EGY | 0.496% | -63.8% | 180 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.07392 | 295.4% | 21.8391% | -281.3% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.09984 | -74.4% | 7.4245% | -95.6% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | 0.09138 | 56.9% | 5.1993% | -67.0% |  |
| 2021-12-21 | CTMX@2015-10-08 | CTMX | -0.11740 | -40.0% | 4.6961% | -60.5% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.04591 | 84.4% | 3.8729% | -49.9% |  |
| 2019-01-07 | LJPC@2004-01-02 | LJPC | 0.07276 | -50.2% | -3.6516% | 47.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.01866 | 193.5% | -3.6107% | 46.5% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.03816 | 92.5% | -3.5295% | 45.5% |  |
| 2018-08-08 | DEPO@2004-01-02 | DEPO | -0.18726 | -16.8% | 3.1410% | -40.5% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.04933 | -60.0% | -2.9595% | 38.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.10

- Top 1% of name-days: -307% of the gross P&L (13% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -1.94% against -1.44%).
- Against the market: long side -3.68% a year (Sharpe -0.30), short side 2.24% (Sharpe 0.21; positive = its names lagged the market); long share 256%. Raw: long 4.18%, short -5.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | -0.65% | -0.06 | 0.68 |
| mid | 76% | -1.09% | -0.11 | 0.22 |
| high | -21% | 0.31% | 0.09 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 1.858% | -129.2% | 284 |
| ITCI@2014-01-31 | ITCI | -0.972% | 67.6% | 340 |
| DEPO@2004-01-02 | ASRT | 0.838% | -58.3% | 169 |
| CLVS@2011-11-16 | CLVS | -0.671% | 46.7% | 284 |
| MRTX@2013-07-15 | MRTX | -0.670% | 46.6% | 103 |
| AFFY@2006-12-15 | AFFY | -0.646% | 44.9% | 151 |
| GPRE@2006-03-15 | GPRE | -0.629% | 43.7% | 313 |
| VOG@2011-03-01 | EOX | -0.583% | 40.5% | 66 |
| VNDA@2006-04-12 | VNDA | 0.575% | -40.0% | 504 |
| GDOT@2010-07-22 | GDOT | 0.540% | -37.5% | 247 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.07625 | 295.4% | 22.5271% | -156.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.04191 | 193.5% | -8.1100% | 56.5% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | 0.10081 | 56.9% | 5.7362% | -39.9% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.07022 | 79.9% | -5.6141% | 39.1% |  |
| 2018-08-08 | DEPO@2004-01-02 | DEPO | -0.31547 | -16.8% | 5.2916% | -36.8% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.05839 | -74.4% | 4.3422% | -30.2% |  |
| 2019-01-07 | LJPC@2004-01-02 | LJPC | 0.08387 | -50.2% | -4.2095% | 29.3% |  |
| 2021-12-21 | CTMX@2015-10-08 | CTMX | -0.10491 | -40.0% | 4.1963% | -29.2% |  |
| 2014-10-17 | ZONA@2004-01-02 | RPRX | 0.08174 | -40.0% | -3.2665% | 22.7% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.06826 | 46.8% | -3.1969% | 22.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.19 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **49,814**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
