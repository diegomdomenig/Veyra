# r2_pr58_liq_shock__xpx

LIQU after removing the price trend, the 21-session return and sum of |r|.

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.56 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.54 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 13% / -1% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.53 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.33 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 0.19% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / 0.60% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.77 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.45 | 0.68 |
| residual Sharpe after momentum and reversal | 0.56 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.73 |
| rank IC x 100 | 0.04 | -0.01 |
| IC t-stat | 0.53 | -0.15 |
| P&L t-stat, gross, unsmoothed | 1.33 | 2.01 |
| Sharpe, gross, best-net half-life | 0.52 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.34 |
| best-net half-life | 40 | 40 |
| style R² | 0.30 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.55 | **0.56** | 0.08 | -0.04 | 0.06 |
| unsmoothed (h0) | 0.45 | 0.39 | 0.07 | -0.00 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.27 | -0.20 | 0.17 | 0.03 | -0.06 | 0.25 | 0.11 | 0.09 | 0.15 | 0.22 | -0.21 | -0.19 | -0.26 | -0.16 | 0.18 | 0.30 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.10 | 0.45 | -1.76% | 2.22% | 17.6% |
| 2 | -0.41 | 0.45 | -0.66% | 1.13% | 9.0% |
| 5 | -0.23 | 0.46 | -0.36% | 0.85% | 6.7% |
| 10 | -0.07 | 0.51 | -0.11% | 0.68% | 5.4% |
| 20 | 0.06 | 0.55 | 0.10% | 0.54% | 4.3% |
| 40 | 0.11 | 0.52 | 0.19% | 0.44% | 3.5% |
| 60 | 0.11 | 0.49 | 0.19% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.05 | 0.06 | 0.07 | 0.08 | 0.07 | 0.05 | 0.08 | 0.10 | 0.10 | 0.11 | 0.10 | 0.12 | 0.12 | 0.13 | 0.12 | 0.14 | 0.14 | 0.15 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | -0.44 | -1.08 | 0.12 | -1.71 | -0.41 | -0.95 |
| 2013 | -0.15 | -0.78 | -1.43 | -1.12 | -3.19 | -0.36 | -0.92 |
| 2014 | 0.40 | 1.23 | 0.46 | 0.96 | -1.44 | 1.51 | 0.85 |
| 2015 | 0.33 | 1.69 | 1.08 | 1.31 | -0.64 | 1.69 | 1.17 |
| 2016 | -0.39 | -0.58 | -1.09 | -0.55 | -2.31 | -0.93 | -1.35 |
| 2017 | -0.07 | 1.16 | 0.52 | 1.42 | -0.80 | 1.21 | 0.68 |
| 2018 | -0.15 | -0.04 | -0.76 | -0.70 | -3.12 | -0.16 | -0.77 |
| 2019 | -0.56 | -1.09 | -1.50 | -1.42 | -2.78 | -0.83 | -1.18 |
| 2020 | 0.48 | 2.11 | 1.79 | 1.54 | 0.64 | 2.18 | 1.90 |
| 2021 | 0.46 | 1.29 | 0.90 | 1.94 | 0.65 | 0.70 | 0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.55

- Top 1% of name-days: 55% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.85% against 0.89%).
- Against the market: long side 0.38% a year (Sharpe 0.37), short side 0.55% (Sharpe 0.56; positive = its names lagged the market); long share 41%. Raw: long 8.22%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -35% | -0.31% | -0.23 | 0.35 |
| mid | 36% | 0.32% | 0.35 | 0.34 |
| high | 99% | 0.89% | 1.02 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.081% | 9.0% | 2285 |
| STRP@2013-08-01 |  | 0.049% | 5.5% | 565 |
| NVAX@2004-01-02 | NVAX | -0.039% | -4.4% | 985 |
| CODX@2017-07-12 | CODX | -0.036% | -4.0% | 442 |
| OSTK@2004-01-02 | OSTK | -0.034% | -3.8% | 2181 |
| STMP@2004-01-02 |  | -0.033% | -3.7% | 2475 |
| INGN@2014-02-14 | INGN | -0.031% | -3.5% | 1616 |
| CVNA@2017-04-28 | CVNA | 0.031% | 3.4% | 903 |
| MARA@2014-07-28 | MARA | -0.030% | -3.4% | 251 |
| DVN@2004-01-02 | DVN | 0.030% | 3.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00081 | 295.4% | 0.2394% | 2.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00122 | 193.5% | 0.2361% | 2.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00151 | 145.0% | -0.2187% | -2.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00109 | 168.1% | -0.1834% | -2.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00120 | 151.2% | 0.1819% | 2.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00126 | 134.8% | 0.1703% | 1.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00143 | 103.9% | 0.1490% | 1.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00132 | 110.5% | 0.1457% | 1.6% |  |
| 2020-04-16 | CODX@2017-07-12 | CODX | -0.00304 | 43.7% | -0.1326% | -1.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00076 | 172.2% | 0.1309% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: 74% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.68% against 0.71%).
- Against the market: long side 0.27% a year (Sharpe 0.30), short side 0.46% (Sharpe 0.45; positive = its names lagged the market); long share 37%. Raw: long 8.13%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -19% | -0.14% | -0.11 | 0.35 |
| mid | 33% | 0.24% | 0.28 | 0.33 |
| high | 86% | 0.61% | 0.74 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.063% | 8.9% | 2285 |
| CLB@2004-01-02 | CLB | -0.039% | -5.4% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.036% | -5.0% | 985 |
| STRP@2013-08-01 |  | 0.031% | 4.3% | 565 |
| MGNX@2013-10-10 | MGNX | 0.028% | 4.0% | 1742 |
| STMP@2004-01-02 |  | -0.028% | -3.9% | 2463 |
| RDUS@2014-06-06 | RDUS | -0.027% | -3.8% | 1660 |
| NKTR@2004-01-02 | NKTR | -0.027% | -3.8% | 2517 |
| MDRX@2004-01-02 | MDRX | -0.026% | -3.6% | 2517 |
| DVN@2004-01-02 | DVN | 0.025% | 3.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00087 | 193.5% | 0.1687% | 2.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00055 | 295.4% | 0.1632% | 2.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00097 | 168.1% | -0.1632% | -2.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00107 | 145.0% | -0.1550% | -2.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00099 | 151.2% | 0.1499% | 2.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00132 | 103.9% | 0.1376% | 1.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00110 | 114.4% | -0.1257% | -1.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00072 | 170.8% | 0.1233% | 1.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00096 | 121.7% | 0.1165% | 1.6% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00109 | 106.0% | -0.1152% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.13 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **36,738**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
