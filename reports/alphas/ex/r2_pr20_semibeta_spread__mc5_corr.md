# r2_pr20_semibeta_spread__mc5_corr

As __mc_corr, formed every 5 sessions (weekly) instead of 21.

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.05 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.37 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 16% / 12% / 13% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.81 |
| IC t-stat (Newey-West, 10 lags) | 2.56 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 2.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.17 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / 0.59% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.43 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.37 | 0.37 |
| residual Sharpe after momentum and reversal | -0.05 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.43 |
| rank IC x 100 | 0.28 | 0.37 |
| IC t-stat | 2.56 | 2.90 |
| P&L t-stat, gross, unsmoothed | 1.17 | 1.23 |
| Sharpe, gross, best-net half-life | 0.39 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.20 |
| best-net half-life | 5 | 10 |
| style R² | 0.43 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.39 | **-0.05** | 0.22 | 0.23 | 0.29 |
| unsmoothed (h0) | 0.37 | -0.14 | 0.23 | 0.32 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.13 | 0.18 | 0.06 | -0.08 | 0.25 | 0.38 | -0.36 | 0.39 | -0.03 | -0.24 | -0.14 | -0.13 | -0.09 | 0.34 | 0.43 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.37 | 0.12% | 0.65% | 5.1% |
| 2 | 0.08 | 0.37 | 0.20% | 0.50% | 4.0% |
| 5 | 0.12 | 0.39 | 0.28% | 0.41% | 3.2% |
| 10 | 0.11 | 0.39 | 0.26% | 0.35% | 2.8% |
| 20 | 0.10 | 0.37 | 0.21% | 0.32% | 2.5% |
| 40 | 0.09 | 0.35 | 0.18% | 0.29% | 2.3% |
| 60 | 0.07 | 0.33 | 0.13% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.28 | 0.27 | 0.24 | 0.24 | 0.24 | 0.25 | 0.24 | 0.23 | 0.22 | 0.22 | 0.22 | 0.22 | 0.23 | 0.24 | 0.23 | 0.23 | 0.21 | 0.21 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 0.59 | 0.14 | 0.57 | -0.05 | 0.59 | 0.14 |
| 2013 | 0.43 | 1.13 | 0.62 | 1.17 | 0.46 | 1.13 | 0.62 |
| 2014 | -0.05 | 0.16 | -0.26 | 0.36 | -0.17 | 0.16 | -0.26 |
| 2015 | 0.13 | 0.43 | 0.09 | 0.64 | 0.20 | 0.43 | 0.09 |
| 2016 | -0.03 | -1.06 | -1.29 | -1.03 | -1.33 | -1.06 | -1.29 |
| 2017 | 0.90 | 1.74 | 1.34 | 1.44 | 0.88 | 1.74 | 1.34 |
| 2018 | -0.41 | -1.45 | -1.93 | -1.05 | -1.73 | -1.45 | -1.93 |
| 2019 | 0.10 | 0.46 | 0.04 | 0.36 | -0.21 | 0.46 | 0.04 |
| 2020 | 0.72 | 1.46 | 1.30 | 1.05 | 0.89 | 1.46 | 1.30 |
| 2021 | 0.85 | 0.18 | -0.03 | 0.29 | -0.01 | 0.18 | -0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.39

- Top 1% of name-days: 16% of the gross P&L (12% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.86% against 0.93%).
- Against the market: long side 0.35% a year (Sharpe 0.27), short side 0.59% (Sharpe 0.47; positive = its names lagged the market); long share 37%. Raw: long 8.21%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -29% | -0.27% | -0.25 | 0.34 |
| mid | 66% | 0.61% | 0.56 | 0.33 |
| high | 64% | 0.59% | 0.55 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MED@2004-01-02 | MED | -0.035% | -3.8% | 2517 |
| RRGB@2004-01-02 | RRGB | 0.034% | 3.6% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.033% | 3.5% | 2331 |
| SSYS@2004-01-02 | SSYS | -0.032% | -3.5% | 2517 |
| SIG@2004-11-16 | SIG | 0.032% | 3.4% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.031% | 3.3% | 2517 |
| SHOP@2015-05-21 | SHOP | 0.030% | 3.2% | 1407 |
| PBYI@2012-10-19 | PBYI | 0.029% | 3.2% | 1951 |
| TDSC@2004-01-02 | DDD | -0.029% | -3.2% | 2434 |
| SAVE@2011-05-26 | SAVE | 0.029% | 3.1% | 2412 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00068 | 295.4% | 0.2016% | 2.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00148 | 98.0% | -0.1447% | -1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00082 | 171.6% | 0.1415% | 1.5% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00110 | 101.1% | 0.1108% | 1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00070 | 145.0% | 0.1010% | 1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00067 | 151.2% | 0.1009% | 1.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00093 | 108.0% | 0.1007% | 1.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00142 | 68.6% | -0.0976% | -1.0% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00153 | 61.9% | 0.0944% | 1.0% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00132 | 70.5% | 0.0928% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: 8% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.93% against 1.01%).
- Against the market: long side 0.40% a year (Sharpe 0.28), short side 0.62% (Sharpe 0.44; positive = its names lagged the market); long share 39%. Raw: long 8.26%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -28% | -0.28% | -0.24 | 0.34 |
| mid | 70% | 0.71% | 0.60 | 0.33 |
| high | 57% | 0.58% | 0.51 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SSYS@2004-01-02 | SSYS | -0.036% | -3.6% | 2517 |
| MED@2004-01-02 | MED | -0.035% | -3.5% | 2517 |
| SIG@2004-11-16 | SIG | 0.034% | 3.3% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.033% | 3.3% | 2517 |
| RRGB@2004-01-02 | RRGB | 0.033% | 3.2% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.033% | 3.2% | 2331 |
| AMHC@2004-01-02 | TVTY | 0.033% | 3.2% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.032% | 3.1% | 1951 |
| RCII@2004-01-02 | RCII | -0.030% | -3.0% | 2517 |
| TDSC@2004-01-02 | DDD | -0.030% | -2.9% | 2434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00070 | 295.4% | 0.2067% | 2.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00147 | 98.0% | -0.1444% | -1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00081 | 171.6% | 0.1388% | 1.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00085 | 146.0% | 0.1234% | 1.2% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00105 | 101.1% | 0.1058% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00070 | 145.0% | 0.1008% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00057 | 170.8% | 0.0971% | 1.0% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00136 | 70.5% | 0.0956% | 0.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00088 | 108.0% | 0.0946% | 0.9% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00146 | 61.9% | 0.0906% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.32 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **12,056**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
