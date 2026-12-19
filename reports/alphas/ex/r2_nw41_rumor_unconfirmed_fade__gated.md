# r2_nw41_rumor_unconfirmed_fade__gated

As main, gated: graded among the live rumour events only (larger pops shorted against smaller ones).

Family NW, catalogue idea NW41; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.67 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.59 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 46% / 59% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.26 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0059 / 1.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.59 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.47 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 3.68% |
| daily turnover | 11.0% |
| cost-model cost a year | 5.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 4.72% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.57.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.52 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.18 | 0.26 |
| residual Sharpe after momentum and reversal | 0.67 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.42 |
| rank IC x 100 | 0.06 | 0.02 |
| IC t-stat | 1.26 | 0.34 |
| P&L t-stat, gross, unsmoothed | 0.59 | 0.83 |
| Sharpe, gross, best-net half-life | 0.67 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.39 |
| best-net half-life | 10 | 60 |
| style R² | 0.02 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.67 | **0.67** | -0.10 | 0.07 | 0.00 |
| unsmoothed (h0) | 0.18 | 0.12 | -0.12 | 0.31 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.04 | 0.07 | -0.05 | 0.04 | 0.11 | -0.05 | -0.04 | -0.03 | -0.07 | 0.03 | 0.02 | 0.01 | -0.00 | -0.01 | 0.02 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.18 | -3.25% | 5.12% | 40.6% |
| 2 | 0.05 | 0.32 | 0.61% | 2.96% | 23.5% |
| 5 | 0.40 | 0.63 | 3.94% | 1.97% | 15.6% |
| 10 | 0.47 | 0.67 | 3.68% | 1.38% | 11.0% |
| 20 | 0.41 | 0.60 | 2.56% | 0.96% | 7.6% |
| 40 | 0.40 | 0.58 | 2.08% | 0.72% | 5.7% |
| 60 | 0.42 | 0.60 | 2.02% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.01 | -0.01 | 0.01 | 0.05 | 0.02 | 0.06 | 0.12 | 0.08 | 0.05 | 0.04 | 0.10 | 0.04 | 0.03 | 0.08 | 0.07 | 0.05 | 0.05 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.65 | 0.47 | -1.59 | -2.09 | 0.65 | 0.47 |
| 2013 | 0.22 | 0.03 | -0.14 | 1.24 | 0.84 | 0.03 | -0.14 |
| 2014 | 0.28 | 0.88 | 0.62 | -0.00 | -0.57 | 0.88 | 0.62 |
| 2015 | 0.07 | -0.09 | -0.36 | 1.27 | 0.71 | -0.09 | -0.36 |
| 2016 | 0.07 | 0.71 | 0.46 | -0.42 | -0.88 | 0.71 | 0.46 |
| 2017 | -0.20 | -1.07 | -1.33 | -0.79 | -1.38 | -1.07 | -1.33 |
| 2018 | 0.13 | 1.18 | 0.94 | 0.08 | -0.39 | 1.18 | 0.94 |
| 2019 | 0.04 | 1.21 | 0.98 | 1.16 | 0.70 | 1.21 | 0.98 |
| 2020 | -0.20 | 0.68 | 0.48 | 0.90 | 0.54 | 0.68 | 0.48 |
| 2021 | -0.04 | 1.94 | 1.79 | -0.47 | -0.79 | 1.94 | 1.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.67

- Top 1% of name-days: 62% of the gross P&L (46% of the absolute contributions); top 10 names: 59%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 4.38% against 5.31%).
- Against the market: long side 0.60% a year (Sharpe 0.09), short side 4.72% (Sharpe 0.71; positive = its names lagged the market); long share 11%. Raw: long 8.61%, short -3.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.88% | 0.27 | 0.09 |
| mid | -2% | -0.09% | -0.02 | 0.26 |
| high | 85% | 4.52% | 0.75 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | 1.063% | 20.0% | 517 |
| NVAX@2004-01-02 | NVAX | 0.785% | 14.8% | 279 |
| LEAP@2005-06-29 |  | 0.715% | 13.5% | 564 |
| AVII@2004-01-02 | SRPT | 0.574% | 10.8% | 2157 |
| SNAP@2017-03-02 | SNAP | 0.522% | 9.8% | 902 |
| WKHS@2016-01-07 | WKHS | -0.520% | -9.8% | 357 |
| RLYP@2013-11-15 |  | 0.410% | 7.7% | 209 |
| BCRX@2004-01-02 | BCRX | -0.386% | -7.3% | 555 |
| DPHC@2019-04-17 | RIDE | -0.380% | -7.2% | 115 |
| SPAQ@2018-10-02 | FSR | 0.370% | 7.0% | 209 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.06338 | 112.4% | 7.1248% | 13.4% |  |
| 2012-11-12 | AVII@2004-01-02 | SRPT | -0.12041 | 19.3% | -2.3182% | -4.4% |  |
| 2021-01-14 | TLRY@2018-07-19 | TLRY | 0.09421 | 23.6% | 2.2203% | 4.2% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.03292 | 64.9% | 2.1357% | 4.0% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.05916 | 35.4% | -2.0949% | -3.9% |  |
| 2014-06-11 | SYNA@2004-01-02 | SYNA | -0.07171 | 29.0% | -2.0764% | -3.9% |  |
| 2020-03-24 | LBIO@2015-02-26 | IOVA | -0.05864 | 35.0% | -2.0515% | -3.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.02024 | 97.6% | 1.9759% | 3.7% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.02849 | 67.6% | 1.9264% | 3.6% |  |
| 2021-07-29 | ALEC@2019-02-07 | ALEC | -0.09088 | -21.1% | 1.9158% | 3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: -87% of the gross P&L (14% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 1.54% against 2.08%).
- Against the market: long side -1.00% a year (Sharpe -0.11), short side 3.10% (Sharpe 0.30; positive = its names lagged the market); long share -47%. Raw: long 7.01%, short -4.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.28% | 0.06 | 0.07 |
| mid | 6% | 0.12% | 0.02 | 0.21 |
| high | 81% | 1.69% | 0.19 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LEAP@2005-06-29 | LEAP | 0.840% | 40.4% | 86 |
| TSRO@2012-06-28 | TSRO | -0.778% | -37.4% | 93 |
| WKHS@2016-01-07 | WKHS | -0.770% | -37.0% | 138 |
| ITMN@2004-01-02 | ITMN | -0.717% | -34.4% | 70 |
| LCC@2005-09-27 | AAL | 0.673% | 32.4% | 47 |
| BIIB@2004-01-02 | BIIB | 0.652% | 31.3% | 206 |
| BHVN@2017-05-04 | BHVN | 0.599% | 28.8% | 42 |
| AAPL@2004-01-02 | AAPL | -0.544% | -26.2% | 1102 |
| ICPT@2012-10-11 | ICPT | 0.544% | 26.1% | 150 |
| SPAQ@2018-10-02 | FSR | 0.538% | 25.9% | 69 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.07868 | 112.4% | 8.8445% | 42.5% |  |
| 2021-01-27 | IRBT@2005-11-09 | IRBT | -0.25427 | 27.5% | -6.9924% | -33.6% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.14893 | 35.4% | -5.2734% | -25.4% |  |
| 2020-11-09 | BIIB@2004-01-02 | BIIB | -0.18179 | -28.2% | 5.1205% | 24.6% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | -0.07794 | 58.5% | -4.5572% | -21.9% |  |
| 2021-01-28 | IRBT@2005-11-09 | IRBT | -0.18435 | -24.3% | 4.4795% | 21.5% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.06381 | 67.6% | 4.3142% | 20.8% |  |
| 2016-12-21 | INVN@2011-11-16 | INVN | -0.23416 | 17.6% | -4.1258% | -19.8% |  |
| 2014-06-11 | SYNA@2004-01-02 | SYNA | -0.12579 | 29.0% | -3.6420% | -17.5% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | -0.09588 | 37.1% | -3.5603% | -17.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.09 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **78,941**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
