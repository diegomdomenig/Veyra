# r2_ps11_voltime_rev__1530_hi

__1530 only after heavy volume (av_5 > 0.5: the volume clock is shorter), neutral elsewhere.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.38** |
| Sharpe, gross, unsmoothed | -0.35 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.02 / -0.77 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.41 / -0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 183% / 23% / -46% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.35 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.07 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.51 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -1.76 |
| annual return, net of 5 bps | -1.07% |
| daily turnover | 10.8% |
| cost-model cost a year | 4.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.31% / 0.85% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.21 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.35 | -0.52 |
| residual Sharpe after momentum and reversal | -0.02 | -0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.24 |
| rank IC x 100 | 0.02 | 0.04 |
| IC t-stat | 0.35 | 0.65 |
| P&L t-stat, gross, unsmoothed | -1.07 | -1.69 |
| Sharpe, gross, best-net half-life | 0.23 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.50 |
| best-net half-life | 20 | 10 |
| style R² | 0.41 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.38 | **-0.02** | -0.12 | 0.44 | 0.41 |
| unsmoothed (h0) | -0.35 | -0.77 | 0.02 | 0.64 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.24 | -0.02 | -0.05 | 0.05 | 0.19 | -0.34 | -0.46 | -0.06 | -0.27 | 0.14 | 0.21 | 0.16 | 0.16 | -0.05 | 0.41 | -1.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.74 | -0.35 | -15.35% | 13.14% | 104.3% |
| 2 | -1.40 | 0.04 | -6.11% | 6.06% | 48.1% |
| 5 | -0.79 | 0.32 | -2.63% | 3.44% | 27.3% |
| 10 | -0.51 | 0.38 | -1.36% | 2.13% | 16.9% |
| 20 | -0.46 | 0.23 | -1.07% | 1.36% | 10.8% |
| 40 | -0.50 | 0.03 | -1.15% | 0.97% | 7.7% |
| 60 | -0.57 | -0.10 | -1.33% | 0.85% | 6.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.07 | -0.04 | -0.01 | -0.03 | -0.02 | -0.00 | -0.05 | -0.07 | -0.05 | -0.12 | -0.01 | 0.03 | 0.04 | 0.04 | 0.05 | 0.02 | 0.05 | 0.07 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | 1.60 | 0.43 | -0.73 | -4.41 | 1.47 | 0.62 |
| 2013 | -0.14 | -1.51 | -2.89 | -3.26 | -6.84 | -1.07 | -2.07 |
| 2014 | 0.30 | -0.32 | -1.53 | -0.22 | -3.55 | -0.64 | -1.49 |
| 2015 | -0.09 | -0.88 | -1.88 | -1.69 | -4.80 | -0.71 | -1.43 |
| 2016 | -0.12 | -0.58 | -1.67 | 0.48 | -2.04 | -0.65 | -1.49 |
| 2017 | -0.18 | 0.61 | -0.63 | -1.12 | -4.44 | 0.80 | -0.10 |
| 2018 | 0.55 | 1.11 | -0.03 | 2.48 | -0.44 | -0.02 | -0.83 |
| 2019 | 0.09 | 0.36 | -0.69 | -0.42 | -3.08 | 0.56 | -0.24 |
| 2020 | 0.14 | 1.12 | 0.62 | -0.11 | -1.48 | 0.99 | 0.56 |
| 2021 | -0.08 | 1.02 | 0.35 | -0.37 | -2.06 | 0.59 | 0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.38

- Top 1% of name-days: 183% of the gross P&L (23% of the absolute contributions); top 10 names: -46%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.05% against 1.02%).
- Against the market: long side -0.23% a year (Sharpe -0.12), short side 1.25% (Sharpe 0.51; positive = its names lagged the market); long share -22%. Raw: long 7.63%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.13% | 0.10 | 0.34 |
| mid | 9% | 0.09% | 0.06 | 0.36 |
| high | 78% | 0.80% | 0.61 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -0.131% | -12.9% | 838 |
| OSTK@2004-01-02 | OSTK | -0.110% | -10.8% | 2179 |
| SGMS@2004-01-02 | SGMS | -0.073% | -7.2% | 2517 |
| INHX@2004-06-04 |  | 0.056% | 5.5% | 38 |
| PCYC@2004-01-02 |  | -0.053% | -5.2% | 857 |
| VIR@2019-10-11 | VIR | -0.053% | -5.2% | 245 |
| LEAP@2005-06-29 |  | -0.051% | -5.0% | 564 |
| IMMU@2004-01-02 |  | 0.051% | 5.0% | 924 |
| EROS@2013-11-13 | EROS | -0.051% | -5.0% | 947 |
| SOLR@2008-07-24 |  | -0.050% | -4.9% | 469 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00480 | 121.7% | 0.5841% | 5.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00381 | 140.1% | 0.5336% | 5.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00470 | 112.4% | -0.5283% | -5.2% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00908 | -41.2% | 0.3740% | 3.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00373 | 99.8% | 0.3724% | 3.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00380 | 96.0% | -0.3645% | -3.6% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00469 | 74.3% | -0.3484% | -3.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00429 | -81.2% | 0.3483% | 3.4% | yes |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00365 | 95.2% | -0.3477% | -3.4% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00546 | -62.2% | -0.3391% | -3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.35

- Top 1% of name-days: 92% of the gross P&L (13% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe -0.35 (return a year -1.88% against -1.96%).
- Against the market: long side -2.53% a year (Sharpe -0.59), short side 0.57% (Sharpe 0.12; positive = its names lagged the market); long share 129%. Raw: long 5.35%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | -1.58% | -0.51 | 0.36 |
| mid | -4% | 0.07% | 0.02 | 0.36 |
| high | 23% | -0.45% | -0.18 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLUE@2013-06-19 | BLUE | -0.181% | 9.2% | 287 |
| RETA@2016-05-26 | RETA | -0.179% | 9.1% | 142 |
| ITCI@2014-01-31 | ITCI | 0.169% | -8.6% | 246 |
| AVII@2004-01-02 | SRPT | 0.144% | -7.3% | 463 |
| AER@2006-11-21 | AER | -0.130% | 6.6% | 275 |
| LEAP@2005-06-29 |  | -0.130% | 6.6% | 85 |
| NVTL@2004-01-02 | INSG | -0.128% | 6.5% | 81 |
| GBX@2004-01-02 | GBX | -0.127% | 6.5% | 332 |
| EDIT@2016-02-03 | EDIT | -0.124% | 6.3% | 220 |
| OSTK@2004-01-02 | OSTK | -0.123% | 6.3% | 418 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00898 | 193.5% | 1.7383% | -8.9% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.02260 | 73.9% | 1.6692% | -8.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.01419 | 99.8% | 1.4163% | -7.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01029 | 121.7% | 1.2514% | -6.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01093 | 112.4% | -1.2284% | 6.3% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.01578 | 72.4% | -1.1426% | 5.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00985 | 95.2% | -0.9382% | 4.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00979 | 85.8% | -0.8400% | 4.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00868 | 96.0% | -0.8330% | 4.3% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00962 | 83.4% | 0.8020% | -4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.06 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **7,380**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
