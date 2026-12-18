# r2_pr58_liq_shock__ato

LIQU on |r| / turnover (the Amihud ratio without the market-cap trend).

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.65 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.63 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 14% / 30% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.25 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.74% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.13% / 0.33% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.64 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.23 | 0.28 |
| residual Sharpe after momentum and reversal | 0.65 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.58 |
| rank IC x 100 | 0.02 | 0.04 |
| IC t-stat | 0.25 | 0.36 |
| P&L t-stat, gross, unsmoothed | 0.71 | 0.92 |
| Sharpe, gross, best-net half-life | 0.71 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.37 |
| best-net half-life | 60 | 60 |
| style R² | 0.49 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.71 | **0.65** | 0.21 | -0.03 | 0.24 |
| unsmoothed (h0) | 0.23 | 0.24 | 0.11 | -0.06 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.23 | -0.18 | 0.27 | -0.01 | -0.07 | 0.36 | 0.40 | 0.06 | 0.15 | 0.24 | -0.18 | -0.25 | -0.27 | -0.23 | 0.20 | 0.49 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.20 | 0.23 | -2.13% | 2.28% | 18.1% |
| 2 | -0.46 | 0.33 | -0.81% | 1.14% | 9.0% |
| 5 | -0.21 | 0.42 | -0.37% | 0.85% | 6.7% |
| 10 | 0.02 | 0.54 | 0.04% | 0.68% | 5.4% |
| 20 | 0.22 | 0.66 | 0.40% | 0.54% | 4.3% |
| 40 | 0.34 | 0.71 | 0.64% | 0.45% | 3.6% |
| 60 | 0.38 | 0.71 | 0.74% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.04 | 0.04 | 0.07 | 0.07 | 0.06 | 0.05 | 0.06 | 0.08 | 0.07 | 0.10 | 0.10 | 0.13 | 0.14 | 0.15 | 0.15 | 0.16 | 0.15 | 0.16 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 0.60 | 0.08 | 0.39 | -1.41 | 0.60 | 0.08 |
| 2013 | -0.18 | 0.03 | -0.42 | -1.33 | -3.31 | 0.03 | -0.42 |
| 2014 | 0.43 | 0.82 | 0.35 | 0.82 | -1.27 | 0.82 | 0.35 |
| 2015 | 0.37 | 1.31 | 0.94 | 1.31 | -0.53 | 1.31 | 0.94 |
| 2016 | -0.35 | -0.44 | -0.80 | -0.95 | -2.52 | -0.44 | -0.80 |
| 2017 | -0.10 | 0.97 | 0.51 | 1.08 | -1.17 | 0.97 | 0.51 |
| 2018 | -0.31 | -0.28 | -0.76 | -0.87 | -3.14 | -0.28 | -0.76 |
| 2019 | -0.29 | 0.20 | -0.11 | -0.82 | -2.22 | 0.20 | -0.11 |
| 2020 | 0.36 | 1.89 | 1.67 | 0.68 | -0.09 | 1.89 | 1.67 |
| 2021 | 0.28 | 1.00 | 0.73 | 1.30 | 0.15 | 1.00 | 0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.71

- Top 1% of name-days: 66% of the gross P&L (14% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.21% against 1.41%).
- Against the market: long side 1.13% a year (Sharpe 0.80), short side 0.33% (Sharpe 0.32; positive = its names lagged the market); long share 77%. Raw: long 8.96%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -44% | -0.62% | -0.35 | 0.35 |
| mid | 66% | 0.93% | 0.72 | 0.34 |
| high | 78% | 1.10% | 1.07 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.059% | 4.2% | 2285 |
| FLGT@2016-09-29 | FLGT | 0.054% | 3.8% | 442 |
| GPAC@2015-10-29 | PRPL | 0.043% | 3.0% | 442 |
| STRP@2013-08-01 |  | 0.040% | 2.9% | 565 |
| KERX@2004-01-02 | KERX | 0.040% | 2.8% | 991 |
| SHOP@2015-05-21 | SHOP | 0.039% | 2.8% | 1106 |
| CCXI@2012-02-08 | CCXI | 0.038% | 2.7% | 483 |
| AXSM@2015-11-19 | AXSM | 0.037% | 2.7% | 695 |
| CVNA@2017-04-28 | CVNA | 0.037% | 2.7% | 903 |
| TSLA@2010-06-29 | TSLA | 0.036% | 2.6% | 2408 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00195 | 199.7% | 0.3890% | 2.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00123 | 295.4% | 0.3647% | 2.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00260 | 97.6% | 0.2542% | 1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00146 | 168.1% | -0.2454% | -1.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00084 | 281.1% | 0.2365% | 1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00147 | 145.0% | 0.2134% | 1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00106 | 193.5% | 0.2048% | 1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00107 | 171.6% | 0.1828% | 1.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00135 | 130.0% | -0.1759% | -1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00101 | 170.8% | -0.1722% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: 29% of the gross P&L (12% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.33% against 0.40%).
- Against the market: long side 0.51% a year (Sharpe 0.51), short side -0.07% (Sharpe -0.07; positive = its names lagged the market); long share 117%. Raw: long 8.36%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -95% | -0.38% | -0.26 | 0.33 |
| mid | 81% | 0.33% | 0.36 | 0.33 |
| high | 114% | 0.46% | 0.57 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.043% | 10.7% | 2285 |
| MGNX@2013-10-10 | MGNX | 0.040% | 10.0% | 1742 |
| INGN@2014-02-14 | INGN | -0.036% | -8.9% | 1616 |
| STMP@2004-01-02 |  | -0.033% | -8.1% | 2357 |
| AGIO@2013-07-24 | AGIO | 0.033% | 8.1% | 1868 |
| PBF@2012-12-13 | PBF | 0.033% | 8.1% | 1912 |
| KMRT@2004-01-02 | SHLD | 0.031% | 7.6% | 1490 |
| STRP@2013-08-01 |  | 0.030% | 7.4% | 565 |
| EHTH@2006-10-13 | EHTH | 0.029% | 7.2% | 1720 |
| CLB@2004-01-02 | CLB | -0.029% | -7.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00089 | 295.4% | 0.2620% | 6.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00111 | 199.7% | 0.2214% | 5.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00109 | 168.1% | -0.1837% | -4.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00112 | 151.2% | 0.1690% | 4.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00124 | 130.4% | 0.1614% | 4.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00067 | 230.9% | 0.1555% | 3.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00115 | 114.4% | -0.1315% | -3.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00044 | 281.1% | 0.1246% | 3.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00060 | 193.5% | 0.1152% | 2.9% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00108 | 106.0% | -0.1150% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | -0.05 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **36,668**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
