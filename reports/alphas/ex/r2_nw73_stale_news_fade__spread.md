# r2_nw73_stale_news_fade__spread

Both legs in one book: -z[k] where ST >= 0.6, +z[k] where ST <= 0.2 (variants b + d).

Family NW, catalogue idea NW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.06 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.91 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 105% / 43% / 14% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.58 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.51 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | 0.24% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.61% / 0.54% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.72 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.67 | 0.61 |
| residual Sharpe after momentum and reversal | 1.06 | 1.02 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.77 |
| rank IC x 100 | 0.03 | 0.01 |
| IC t-stat | 0.58 | 0.25 |
| P&L t-stat, gross, unsmoothed | 2.23 | 2.02 |
| Sharpe, gross, best-net half-life | 0.67 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.85 | **1.06** | -0.01 | -0.23 | 0.06 |
| unsmoothed (h0) | 0.67 | 0.85 | -0.02 | -0.27 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.09 | 0.02 | 0.05 | -0.01 | -0.02 | 0.18 | 0.06 | 0.08 | 0.13 | -0.07 | -0.09 | -0.09 | -0.05 | 0.06 | 0.06 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.27 | 0.67 | -6.62% | 9.88% | 78.4% |
| 2 | -0.51 | 0.85 | -1.86% | 4.69% | 37.2% |
| 5 | -0.37 | 0.74 | -1.00% | 2.75% | 21.8% |
| 10 | -0.25 | 0.66 | -0.55% | 1.73% | 13.7% |
| 20 | -0.03 | 0.70 | -0.06% | 1.09% | 8.7% |
| 40 | 0.08 | 0.67 | 0.14% | 0.75% | 6.0% |
| 60 | 0.14 | 0.67 | 0.24% | 0.65% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.02 | 0.01 | 0.00 | -0.01 | -0.03 | 0.03 | -0.01 | -0.01 | -0.02 | -0.02 | -0.01 | -0.03 | 0.02 | -0.02 | 0.01 | 0.01 | 0.02 | -0.03 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 1.00 | -0.52 | 1.08 | -1.04 | -0.13 | -0.76 |
| 2013 | -0.05 | 0.00 | -1.83 | -0.36 | -3.18 | 1.52 | 0.93 |
| 2014 | -0.02 | 0.52 | -1.31 | 0.91 | -1.82 | 0.97 | 0.35 |
| 2015 | 0.22 | 0.53 | -0.90 | 0.37 | -2.01 | 0.37 | -0.18 |
| 2016 | -0.03 | 0.84 | -0.47 | 0.61 | -1.41 | 0.10 | -0.52 |
| 2017 | -0.03 | -0.28 | -1.73 | -0.72 | -2.71 | 0.87 | 0.39 |
| 2018 | -0.16 | 1.21 | -0.23 | 0.55 | -1.43 | 0.87 | 0.36 |
| 2019 | -0.17 | 0.70 | -0.61 | 0.16 | -1.68 | 0.72 | 0.23 |
| 2020 | 0.37 | 1.32 | 0.21 | 0.99 | -0.37 | -0.74 | -1.22 |
| 2021 | 0.06 | 1.94 | 0.93 | 2.55 | 0.96 | 2.25 | 1.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.85

- Top 1% of name-days: 105% of the gross P&L (43% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 3.14% against 3.08%).
- Against the market: long side 1.43% a year (Sharpe 0.46), short side 1.64% (Sharpe 0.51; positive = its names lagged the market); long share 47%. Raw: long 9.29%, short -6.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.52% | 0.27 | 0.16 |
| mid | 37% | 1.15% | 0.47 | 0.28 |
| high | 46% | 1.42% | 0.59 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | 0.206% | 6.7% | 2517 |
| HTI@2004-11-01 | HALO | 0.183% | 5.9% | 2448 |
| PLUG@2004-01-02 | PLUG | 0.157% | 5.1% | 422 |
| OMER@2009-10-08 | OMER | 0.140% | 4.5% | 1714 |
| SGMO@2004-01-02 | SGMO | -0.133% | -4.3% | 1735 |
| MYGN@2004-01-02 | MYGN | 0.130% | 4.2% | 2517 |
| F@2004-01-02 | F | -0.124% | -4.0% | 2472 |
| CCXI@2012-02-08 | CCXI | -0.124% | -4.0% | 409 |
| ISIS@2004-01-02 | IONS | 0.123% | 4.0% | 2516 |
| BKS@2004-01-02 | BKS | -0.123% | -4.0% | 1633 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.01267 | 96.0% | -1.2159% | -3.9% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.01564 | 68.1% | 1.0645% | 3.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00596 | 171.6% | -1.0220% | -3.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.01120 | -84.5% | -0.9468% | -3.1% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00744 | 121.7% | 0.9050% | 2.9% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.01706 | 51.7% | -0.8815% | -2.9% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | -0.01500 | 53.0% | -0.7949% | -2.6% |  |
| 2019-08-09 | NKTR@2004-01-02 | NKTR | 0.02662 | -29.3% | -0.7786% | -2.5% |  |
| 2016-03-01 | PTCT@2013-06-20 | PTCT | -0.02518 | -30.5% | 0.7668% | 2.5% |  |
| 2015-11-24 | WFR@2004-01-02 | SUNE | -0.02051 | 37.3% | -0.7656% | -2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.67

- Top 1% of name-days: 73% of the gross P&L (15% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 3.82% against 3.51%).
- Against the market: long side 1.49% a year (Sharpe 0.36), short side 2.05% (Sharpe 0.47; positive = its names lagged the market); long share 42%. Raw: long 9.35%, short -5.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | -0.34% | -0.12 | 0.16 |
| mid | 35% | 1.23% | 0.35 | 0.27 |
| high | 75% | 2.62% | 0.78 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIMT@2015-08-06 | AIMT | -0.369% | -10.5% | 36 |
| ALNY@2004-05-28 | ALNY | 0.339% | 9.7% | 322 |
| ENDP@2004-01-02 | ENDP | -0.255% | -7.3% | 295 |
| SGMO@2004-01-02 | SGMO | -0.248% | -7.1% | 100 |
| F@2004-01-02 | F | -0.241% | -6.9% | 981 |
| AMD@2004-01-02 | AMD | 0.233% | 6.6% | 510 |
| HTI@2004-11-01 | HALO | 0.228% | 6.5% | 229 |
| AVII@2004-01-02 | SRPT | 0.213% | 6.1% | 292 |
| GOGO@2013-06-21 | GOGO | -0.206% | -5.9% | 229 |
| FB@2012-05-18 | FB | -0.191% | -5.4% | 1159 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.01952 | 171.6% | -3.3497% | -9.6% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.06230 | -38.4% | -2.3917% | -6.8% |  |
| 2019-01-02 | WATT@2014-03-28 | WATT | 0.10162 | 18.7% | 1.8956% | 5.4% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.02497 | -59.5% | -1.4864% | -4.2% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.02137 | 68.1% | 1.4544% | 4.2% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | -0.02597 | 53.0% | -1.3760% | -3.9% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | 0.03824 | -35.8% | -1.3696% | -3.9% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.01533 | 83.4% | 1.2783% | 3.6% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.02216 | 57.0% | -1.2628% | -3.6% |  |
| 2017-08-09 | ZYNE@2015-08-05 | ZYNE | -0.05791 | 21.2% | -1.2284% | -3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.09 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **83,533**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
