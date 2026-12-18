# r2_nw19_news_day_momentum__flip_nresid

__nresid reversed: minus news-day momentum residualised on total 12-1 momentum within size half (momentum-neutral).

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.46 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -107% / 17% / -19% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.91 |
| IC t-stat (Newey-West, 10 lags) | 6.29 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 6.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.55 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / 0.40% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.59 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.51 | 0.59 |
| residual Sharpe after momentum and reversal | 0.46 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.68 |
| rank IC x 100 | 0.43 | 0.57 |
| IC t-stat | 6.29 | 7.55 |
| P&L t-stat, gross, unsmoothed | 1.55 | 1.78 |
| Sharpe, gross, best-net half-life | 0.47 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.29 |
| best-net half-life | 20 | 20 |
| style R² | 0.15 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **0.46** | 0.07 | -0.00 | 0.02 |
| unsmoothed (h0) | 0.51 | 0.46 | 0.07 | -0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.04 | -0.13 | 0.01 | 0.01 | -0.24 | 0.14 | 0.04 | 0.02 | 0.15 | -0.01 | -0.00 | 0.08 | 0.04 | -0.03 | 0.15 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.51 | -0.18% | 1.07% | 8.5% |
| 2 | 0.05 | 0.44 | 0.11% | 0.63% | 5.0% |
| 5 | 0.06 | 0.40 | 0.14% | 0.51% | 4.0% |
| 10 | 0.06 | 0.37 | 0.13% | 0.44% | 3.5% |
| 20 | 0.18 | 0.47 | 0.40% | 0.39% | 3.1% |
| 40 | 0.17 | 0.45 | 0.37% | 0.36% | 2.9% |
| 60 | 0.16 | 0.43 | 0.34% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.42 | 0.40 | 0.41 | 0.40 | 0.40 | 0.40 | 0.41 | 0.41 | 0.42 | 0.42 | 0.40 | 0.41 | 0.42 | 0.41 | 0.41 | 0.40 | 0.41 | 0.40 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 0.97 | 0.27 | 0.97 | 0.27 | 1.13 | 0.77 |
| 2013 | 0.31 | -0.04 | -0.90 | -0.04 | -0.90 | -0.50 | -0.90 |
| 2014 | 0.18 | -0.23 | -0.97 | -0.23 | -0.97 | -0.25 | -0.60 |
| 2015 | 0.55 | 3.09 | 2.36 | 3.09 | 2.36 | 2.90 | 2.56 |
| 2016 | 0.90 | 2.30 | 1.74 | 2.30 | 1.74 | 1.86 | 1.55 |
| 2017 | 0.35 | 0.48 | -0.20 | 0.48 | -0.20 | 0.11 | -0.22 |
| 2018 | 0.72 | 0.67 | 0.06 | 0.67 | 0.06 | 0.97 | 0.65 |
| 2019 | 0.35 | 0.44 | -0.11 | 0.44 | -0.11 | 0.17 | -0.11 |
| 2020 | 0.09 | -1.86 | -2.36 | -1.86 | -2.36 | -1.34 | -1.58 |
| 2021 | 0.43 | 0.41 | -0.01 | 0.41 | -0.01 | 0.56 | 0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: -107% of the gross P&L (17% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.17% against 1.14%).
- Against the market: long side 0.54% a year (Sharpe 0.21), short side 0.50% (Sharpe 0.17; positive = its names lagged the market); long share 52%. Raw: long 8.41%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.45% | 0.43 | 0.14 |
| mid | 50% | 0.57% | 0.43 | 0.32 |
| high | 10% | 0.12% | 0.07 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.151% | 13.3% | 1821 |
| NVAX@2004-01-02 | NVAX | -0.127% | -11.2% | 985 |
| MNK@2013-07-01 | MNK | -0.118% | -10.4% | 1302 |
| MRNA@2018-12-07 | MRNA | -0.107% | -9.4% | 525 |
| AXSM@2015-11-19 | AXSM | -0.101% | -8.9% | 695 |
| GME@2004-01-02 | GME | -0.100% | -8.8% | 2285 |
| PTCT@2013-06-20 | PTCT | 0.094% | 8.3% | 1820 |
| DXCM@2005-04-14 | DXCM | 0.092% | 8.1% | 1876 |
| CLVS@2011-11-16 | CLVS | 0.090% | 7.9% | 1896 |
| MU@2004-01-02 | MU | -0.087% | -7.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00287 | 295.4% | 0.8472% | 7.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00270 | 199.7% | -0.5391% | -4.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00264 | 193.5% | 0.5110% | 4.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00351 | 145.0% | -0.5094% | -4.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00355 | 109.7% | 0.3891% | 3.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00363 | 98.0% | -0.3561% | -3.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00313 | 112.4% | 0.3523% | 3.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00387 | 87.3% | -0.3382% | -3.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00183 | 170.8% | 0.3120% | 2.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00292 | 103.9% | -0.3032% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.52 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **71,031**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
